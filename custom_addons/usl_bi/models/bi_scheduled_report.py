# usl_bi/models/bi_scheduled_report.py

import base64
import csv
import functools
import io
import json
import logging
from odoo import api, fields, models, _
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class BIScheduledReport(models.Model):
    _name = "usl.bi.scheduled.report"
    _description = "BI Scheduled Report Distribution"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "next_run ASC, name ASC"
    _rec_name = "name"
    _check_company_auto = True

    name = fields.Char(string="Schedule Name", required=True, index=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company", default=lambda self: self.env.company,
        required=True, index=True,
    )

    # ── Source ────────────────────────────────────────────

    dashboard_id = fields.Many2one(
        "usl.bi.dashboard", string="Source Dashboard",
        index=True,
    )
    custom_report_id = fields.Many2one(
        "usl.bi.custom.report", string="Source Custom Report",
        index=True,
    )
    grafana_url = fields.Char(
        string="Grafana Panel URL",
        help="If set, export a Grafana panel screenshot/link instead.",
    )

    # ── Schedule ──────────────────────────────────────────

    interval_type = fields.Selection([
        ("daily", "Daily"),
        ("weekly", "Weekly"),
        ("monthly", "Monthly"),
        ("quarterly", "Quarterly"),
    ], string="Frequency", required=True, default="weekly")
    day_of_week = fields.Selection([
        ("0", "Monday"), ("1", "Tuesday"), ("2", "Wednesday"),
        ("3", "Thursday"), ("4", "Friday"), ("5", "Saturday"),
        ("6", "Sunday"),
    ], string="Day of Week", default="4")  # Friday
    day_of_month = fields.Integer(string="Day of Month", default=1)
    hour = fields.Integer(string="Hour (0-23)", default=8)

    # ── Recipients ────────────────────────────────────────

    recipient_ids = fields.Many2many(
        "res.partner", string="Recipients",
        domain="[('email', '!=', False)]",
    )
    recipient_group_ids = fields.Many2many(
        "res.groups", string="Recipient Groups",
        help="All users in these groups will receive the report.",
    )
    extra_emails = fields.Text(
        string="Additional Emails",
        help="Comma-separated list of additional email addresses.",
    )

    # ── Format ────────────────────────────────────────────

    export_format = fields.Selection([
        ("pdf", "PDF"),
        ("xlsx", "Excel (xlsx)"),
        ("csv", "CSV"),
    ], string="Format", required=True, default="pdf")
    email_subject = fields.Char(string="Email Subject")
    email_body = fields.Text(string="Email Body")

    # ── Status ────────────────────────────────────────────

    state = fields.Selection([
        ("active", "Active"),
        ("paused", "Paused"),
        ("error", "Error"),
    ], string="Status", default="active", tracking=True)
    last_run = fields.Datetime(string="Last Run", readonly=True)
    next_run = fields.Datetime(string="Next Run", compute="_compute_next_run", store=True)
    last_run_status = fields.Selection([
        ("success", "Success"), ("error", "Error"),
    ], string="Last Run Status", readonly=True)
    last_run_message = fields.Text(string="Last Run Message", readonly=True)

    @api.depends("interval_type", "day_of_week", "day_of_month", "hour")
    def _compute_next_run(self):
        from datetime import datetime, timedelta
        now = fields.Datetime.now()
        for rec in self:
            if rec.state != "active":
                rec.next_run = False
                continue
            # Simple next-run calculation — production would use a proper scheduler
            if rec.interval_type == "daily":
                next_run = now.replace(hour=rec.hour, minute=0, second=0)
                if next_run <= now:
                    next_run += timedelta(days=1)
            elif rec.interval_type == "weekly":
                target_dow = int(rec.day_of_week)
                current_dow = now.weekday()
                days_ahead = target_dow - current_dow
                if days_ahead <= 0:
                    days_ahead += 7
                next_run = (now + timedelta(days=days_ahead)).replace(
                    hour=rec.hour, minute=0, second=0,
                )
            else:
                next_run = now.replace(day=rec.day_of_month, hour=rec.hour, minute=0, second=0)
                if next_run <= now:
                    if rec.day_of_month > 28:
                        next_run += timedelta(days=31)
                    else:
                        # next month
                        m = now.month + 1
                        y = now.year + (1 if m > 12 else 0)
                        m = 1 if m > 12 else m
                        next_run = now.replace(year=y, month=m, day=min(rec.day_of_month, 28),
                                              hour=rec.hour, minute=0, second=0)
            rec.next_run = next_run

    _sql_constraints = [
        ("unique_schedule_name_per_company",
         "UNIQUE(name, company_id)",
         "A scheduled report with this name already exists."),
    ]

    # ── Actions ───────────────────────────────────────────

    def action_pause(self):
        self.write({"state": "paused"})

    def action_resume(self):
        self.write({"state": "active"})

    def action_run_now(self):
        """Execute this scheduled report immediately."""
        self.ensure_one()
        self._execute_report()
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("Report Sent"),
                "message": _("Report '%(name)s' has been sent to %(count)d recipients.",
                             name=self.name,
                             count=len(self._get_recipients())),
                "type": "success",
            },
        }

    def _get_recipients(self):
        """Get all recipient email addresses."""
        emails = set()
        for partner in self.recipient_ids:
            if partner.email:
                emails.add(partner.email)
        for group in self.recipient_group_ids:
            for user in group.users:
                if user.partner_id.email:
                    emails.add(user.partner_id.email)
        if self.extra_emails:
            for e in self.extra_emails.split(","):
                e = e.strip()
                if e:
                    emails.add(e)
        return list(emails)

    def _collect_source_rows(self):
        """Live-computed rows for this schedule's source.

        Dashboard sources use ``get_dashboard_widget_data`` (live compute,
        never the possibly-stale cache); custom-report sources search_read
        the saved query, capped at 5000 rows like the export wizard.
        """
        if self.dashboard_id:
            data = self.env["usl.bi.dashboard"].sudo().get_dashboard_widget_data(
                self.dashboard_id.id)
            return [
                {
                    "widget": r.get("title", ""),
                    "value": r.get("value", 0),
                    "display": r.get("display", ""),
                    "last_computed": "",
                }
                for r in (data or [])
            ]
        if self.custom_report_id:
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
                return self.env[report.query_model].sudo().search_read(
                    domain, fields_list, limit=5000)
        return []

    def _render_attachment(self):
        """Generate the report file for this schedule.

        Returns (ir.attachment record, filename). Honours export_format:
        pdf via the scheduled QWeb template, xlsx via openpyxl, csv via
        the stdlib writer — the same engines the export wizard uses.
        """
        self.ensure_one()
        rows = self._collect_source_rows()
        if not rows:
            raise UserError(_("No data available for the configured source."))

        safe_name = (self.name or "bi_report").strip().replace(" ", "_").replace("/", "-")
        ts = fields.Datetime.now().strftime("%Y%m%d_%H%M%S")

        if self.export_format == "xlsx":
            try:
                import openpyxl
            except ImportError:
                raise UserError(
                    _("openpyxl is not installed. Please install it to export Excel files."))
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "BI Report"
            headers = list(rows[0].keys())
            ws.append(headers)
            for row in rows:
                ws.append([row.get(h, "") for h in headers])
            output = io.BytesIO()
            wb.save(output)
            content = output.getvalue()
            filename = f"{safe_name}_{ts}.xlsx"
            mimetype = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        elif self.export_format == "csv":
            buf = io.StringIO()
            writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
            content = buf.getvalue().encode("utf-8")
            filename = f"{safe_name}_{ts}.csv"
            mimetype = "text/csv"
        else:
            widget_payload = [
                {
                    "id": r.get("widget"),
                    "title": r.get("widget", ""),
                    "display": r.get("display") or r.get("value") or "-",
                }
                for r in rows
            ]
            pdf_content, _ = self.env["ir.actions.report"].sudo()._render_qweb_pdf(
                "usl_bi.action_report_bi_scheduled", self.id,
                data={
                    "report_name": self.name,
                    "date_from": fields.Date.today().strftime("%Y-%m-%d"),
                    "date_to": fields.Date.today().strftime("%Y-%m-%d"),
                    "export_date": fields.Datetime.now().isoformat(),
                    "dashboard_data": widget_payload,
                },
            )
            if not pdf_content:
                raise UserError(_("PDF generation produced no content."))
            content = pdf_content
            filename = f"{safe_name}_{ts}.pdf"
            mimetype = "application/pdf"

        attachment = self.env["ir.attachment"].sudo().create({
            "name": filename,
            "type": "binary",
            "datas": base64.b64encode(content),
            "res_model": self._name,
            "res_id": self.id,
            "mimetype": mimetype,
        })
        return attachment, filename

    def _execute_report(self):
        """Generate and email the scheduled report."""
        self.ensure_one()
        try:
            recipients = self._get_recipients()
            if not recipients:
                raise UserError(_("No recipients configured."))

            attachment, _filename = self._render_attachment()

            subject = self.email_subject or _(self.name)
            body = self.email_body or _("Please find attached the scheduled report: %(name)s.",
                                        name=self.name)

            # Send email via Odoo mail
            self.env["mail.mail"].sudo().create({
                "subject": subject,
                "body_html": f"<p>{body}</p>",
                "email_from": self.company_id.email or self.env.user.email,
                "email_to": ",".join(recipients),
                "state": "outgoing",
                "attachment_ids": [(6, 0, [attachment.id])],
            })

            self.write({
                "last_run": fields.Datetime.now(),
                "last_run_status": "success",
                "last_run_message": _("Sent to %(count)d recipients", count=len(recipients)),
            })
            _logger.info("Scheduled report '%s' sent to %d recipients", self.name, len(recipients))

        except Exception as e:
            self.write({
                "last_run": fields.Datetime.now(),
                "last_run_status": "error",
                "last_run_message": str(e)[:500],
            })
            _logger.exception("Scheduled report '%s' failed: %s", self.name, e)

    # ── Cron Method ───────────────────────────────────────

    @api.model
    def _cron_dispatch_scheduled_reports(self):
        """Scheduled action: dispatch all due scheduled reports."""
        now = fields.Datetime.now()
        due_reports = self.search([
            ("state", "=", "active"),
            ("next_run", "<=", now),
        ])
        for report in due_reports:
            try:
                report._execute_report()
            except Exception as e:
                _logger.exception("Error dispatching report '%s': %s", report.name, e)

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
