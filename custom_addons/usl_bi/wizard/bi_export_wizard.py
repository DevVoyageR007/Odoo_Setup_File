# usl_bi/wizard/bi_export_wizard.py

import base64
import csv
import io
import json
import logging
from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class BIExportWizard(models.TransientModel):
    _name = "usl.bi.export.wizard"
    _description = "BI Export Wizard"

    dashboard_id = fields.Many2one("usl.bi.dashboard", string="Dashboard")
    custom_report_id = fields.Many2one("usl.bi.custom.report", string="Custom Report")
    export_format = fields.Selection([
        ("csv", "CSV"),
        ("xlsx", "Excel (xlsx)"),
        ("pdf", "PDF"),
    ], string="Export Format", required=True, default="csv")
    include_charts = fields.Boolean(string="Include Charts", default=False)
    filename = fields.Char(string="Filename")

    def action_export(self):
        """Execute the export and return the file."""
        self.ensure_one()

        if self.export_format == "csv":
            return self._export_csv()
        elif self.export_format == "xlsx":
            return self._export_xlsx()
        elif self.export_format == "pdf":
            return self._export_pdf()
        return None

    def _export_csv(self):
        """Export as CSV."""
        data = self._get_export_data()
        if not data:
            raise UserError(_("No data to export."))

        output = io.StringIO()
        if data:
            writer = csv.DictWriter(output, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)

        filename = self.filename or f"bi_export_{fields.Datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        attachment = self.env["ir.attachment"].create({
            "name": filename,
            "type": "binary",
            "datas": base64.b64encode(output.getvalue().encode("utf-8")),
            "res_model": self._name,
            "res_id": self.id,
            "mimetype": "text/csv",
        })
        return {
            "type": "ir.actions.act_url",
            "url": f"/web/content/{attachment.id}?download=true",
            "target": "self",
        }

    def _export_xlsx(self):
        """Export as Excel (xlsx) using openpyxl."""
        try:
            import openpyxl
        except ImportError:
            raise UserError(
                _("openpyxl is not installed. Please install it to export Excel files."))

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "BI Export"

        data = self._get_export_data()
        if data:
            # Header
            headers = list(data[0].keys())
            ws.append(headers)
            # Data rows
            for row in data:
                ws.append([row.get(h, "") for h in headers])

        output = io.BytesIO()
        wb.save(output)
        output.seek(0)

        filename = self.filename or f"bi_export_{fields.Datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        attachment = self.env["ir.attachment"].create({
            "name": filename,
            "type": "binary",
            "datas": base64.b64encode(output.read()),
            "res_model": self._name,
            "res_id": self.id,
            "mimetype": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        })
        return {
            "type": "ir.actions.act_url",
            "url": f"/web/content/{attachment.id}?download=true",
            "target": "self",
        }

    def _export_pdf(self):
        """Export as PDF using QWeb report template."""
        self.ensure_one()
        data = self._get_export_data()
        if not data:
            raise UserError(_("No data to export."))

        filename = self.filename or f"bi_export_{fields.Datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"

        # Build report context
        report_context = {
            "export_data": data,
            "export_format": "pdf",
            "title": self.dashboard_id.name if self.dashboard_id else "BI Export",
            "export_date": fields.Datetime.now(),
            "include_charts": self.include_charts,
        }

        # Generate PDF via ir.actions.report
        pdf_content, _ = self.env["ir.actions.report"].sudo()._render_qweb_pdf(
            "usl_bi.action_report_bi_export", self.id, data=report_context
        )

        if not pdf_content:
            raise UserError(_("PDF generation produced no content."))

        # Create attachment and return download
        attachment = self.env["ir.attachment"].sudo().create({
            "name": filename,
            "type": "binary",
            "datas": base64.b64encode(pdf_content),
            "res_model": self._name,
            "res_id": self.id,
            "mimetype": "application/pdf",
        })

        return {
            "type": "ir.actions.act_url",
            "url": f"/web/content/{attachment.id}?download=true",
            "target": "self",
        }

    def _get_export_data(self):
        """Collect widget data or report data for export."""
        rows = []
        if self.dashboard_id:
            for widget in self.dashboard_id.widget_ids.filtered("active"):
                rows.append({
                    "widget": widget.title,
                    "value": widget.cached_value,
                    "display": widget.cached_value_display or "",
                    "last_computed": str(widget.last_computed or ""),
                })
        elif self.custom_report_id:
            report = self.custom_report_id
            try:
                domain = json.loads(report.filter_domain_json or "[]")
            except json.JSONDecodeError:
                domain = []
            try:
                fields_list = json.loads(report.field_ids_json or "[]")
            except json.JSONDecodeError:
                fields_list = ["id", "name"]
            if report.query_model in self.env:
                records = self.env[report.query_model].search_read(domain, fields_list, limit=5000)
                rows = records
        return rows
