"""Previous-day attendance finalization.

At 03:00 AM (company time) the previous calendar day's raw middleware
punches are settled into ONE ``hr.attendance`` record per employee per day:

    attendance.device.log  (source == "middleware_api")
        → group by employee + company-local calendar date
        → sort chronologically
        → derive IN / OUT / BREAK
        → attendance.calculation.engine
        → hr.attendance  (finalization_date set)

The job is:

- **timezone-safe** — the previous-day boundary is computed in the company's
  configured timezone, never the server's UTC date;
- **idempotent** — safe to re-run: the same raw punches always derive the same
  settled record, and only one ``hr.attendance`` row exists per employee/day;
- **non-destructive** — raw ``attendance.device.log`` rows are never deleted,
  and today's live records are never touched.

``usl.attendance.finalization.state``
    One monitoring row per (company, date) recording status, timestamps and
    counters so retries and manual runs are traceable.
"""

import logging
from datetime import date, datetime, time, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo import api, fields, models

_logger = logging.getLogger(__name__)


class UslAttendanceFinalizationState(models.Model):
    _name = "usl.attendance.finalization.state"
    _description = "Attendance Finalization State (per company + date)"
    _rec_name = "date"
    _order = "date desc, id desc"

    company_id = fields.Many2one(
        "res.company", string="Company", required=True, ondelete="cascade",
    )
    date = fields.Date(string="Finalized Date", required=True, index=True)
    state = fields.Selection(
        [("pending", "Pending"),
         ("running", "Running"),
         ("success", "Success"),
         ("partial", "Partial"),
         ("error", "Error")],
        string="Status", default="pending",
    )
    started_at = fields.Datetime(string="Started At")
    completed_at = fields.Datetime(string="Completed At")
    raw_events_total = fields.Integer(string="Raw Events", default=0)
    raw_events_processed = fields.Integer(string="Raw Events Processed", default=0)
    employees_processed = fields.Integer(string="Employees Processed", default=0)
    successful_records = fields.Integer(string="Successful Records", default=0)
    failed_records = fields.Integer(string="Failed Records", default=0)
    unmatched_events = fields.Integer(string="Unmatched Events", default=0)
    duplicate_events_ignored = fields.Integer(string="Duplicates Ignored", default=0)
    error_details = fields.Text(string="Error Details")

    _sql_constraints = [
        ("unique_finalization_date",
         "UNIQUE(company_id, date)",
         "Only one finalization state per company and date."),
    ]

    @api.model
    def _get_or_create(self, company, local_date):
        """Return the state row for ``(company, local_date)``, creating it
        if necessary."""
        rec = self.sudo().search([
            ("company_id", "=", company.id),
            ("date", "=", local_date),
        ], limit=1)
        if not rec:
            rec = self.sudo().create({
                "company_id": company.id,
                "date": local_date,
            })
        return rec


class UslAttendanceFinalizationService(models.AbstractModel):
    _name = "usl.attendance.finalization.service"
    _description = "Previous-Day Attendance Finalization Service"

    # ══════════════════════════════════════════════════════════════════════
    # Timezone helpers
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _company_tz(self, company):
        """Return the pytz timezone for *company* (config or calendar or UTC)."""
        tz_name = None
        if company:
            tz_name = (
                company.attendance_timezone
                or (company.resource_calendar_id.tz
                    if company.resource_calendar_id else None)
            )
        tz_name = tz_name or "UTC"
        try:
            return pytz_timezone(tz_name)
        except Exception:
            _logger.warning("Unrecognised company timezone %r — falling back to UTC",
                            tz_name)
            return pytz_utc

    @api.model
    def _local_today(self, company, now=None):
        """Today's date in the company timezone.

        :param now: optional timezone-aware datetime for deterministic tests.
        """
        tz = self._company_tz(company)
        if now is None:
            now = datetime.now(tz)
        elif now.tzinfo is None:
            now = tz.localize(now)
        return now.astimezone(tz).date()

    @api.model
    def _previous_day(self, company, now=None):
        """The previous calendar day in the company timezone."""
        return self._local_today(company, now) - timedelta(days=1)

    @api.model
    def _day_utc_window(self, company, local_date):
        """Return ``(start_utc, end_utc)`` naive UTC datetimes spanning the
        company-local calendar day *local_date*.

        This is the timezone-safe query window — never a naive
        ``event_time::date = yesterday``.
        """
        tz = self._company_tz(company)
        start_local = tz.localize(datetime.combine(local_date, time.min))
        end_local = tz.localize(
            datetime.combine(local_date + timedelta(days=1), time.min))
        return (
            start_local.astimezone(pytz_utc).replace(tzinfo=None),
            end_local.astimezone(pytz_utc).replace(tzinfo=None),
        )

    # ══════════════════════════════════════════════════════════════════════
    # Finalization entry points
    # ══════════════════════════════════════════════════════════════════════
    #
    # Settlement (day-structure derivation + the ``hr.attendance`` upsert) is
    # delegated to the common reconciliation layer ``attendance.reconciliation``.
    # This service keeps only the finalization-specific orchestration: selecting
    # the previous day, today/future restrictions, state tracking and the cron.

    @api.model
    def finalize_date(self, company=None, local_date=None, now=None):
        """Finalize *local_date* (a company-local calendar date).

        Refuses to finalize today or a future date.  Returns a summary dict.

        :param company:     ``res.company`` (defaults to ``self.env.company``).
        :param local_date:  ``date``/``datetime`` (defaults to previous day).
        :param now:         optional aware datetime for deterministic tests.
        """
        company = company or self.env.company
        if local_date is None:
            local_date = self._previous_day(company, now)
        if isinstance(local_date, datetime):
            local_date = local_date.date()
        if not isinstance(local_date, date):
            return {"status": "error", "message": "Invalid date", "date": None}

        today = self._local_today(company, now)
        if local_date >= today:
            _logger.warning("Finalization refused: %s is not in the past", local_date)
            return {
                "status": "error",
                "message": "Cannot finalize today or a future date.",
                "date": str(local_date),
            }

        start_utc, end_utc = self._day_utc_window(company, local_date)
        state = self.env["usl.attendance.finalization.state"]._get_or_create(
            company, local_date)
        state.sudo().write({
            "state": "running",
            "started_at": fields.Datetime.now(),
            "completed_at": False,
            "raw_events_total": 0,
            "raw_events_processed": 0,
            "employees_processed": 0,
            "successful_records": 0,
            "failed_records": 0,
            "unmatched_events": 0,
            "duplicate_events_ignored": 0,
            "error_details": False,
        })

        recon = self.env["attendance.reconciliation"].reconcile_date(
            local_date, start_utc, end_utc)

        failed = recon["failed_records"]
        final_state = "success" if failed == 0 else "partial"
        state.sudo().write({
            "state": final_state,
            "completed_at": fields.Datetime.now(),
            "raw_events_total": recon["raw_events_total"],
            "raw_events_processed": recon["raw_events_processed"],
            "employees_processed": recon["employees_processed"],
            "successful_records": recon["successful_records"],
            "failed_records": recon["failed_records"],
            "unmatched_events": recon["unmatched_events"],
            "duplicate_events_ignored": 0,
            "error_details": ("\n".join(recon["errors"])[:4000]) if recon["errors"] else False,
        })

        return {
            "status": final_state,
            "date": str(local_date),
            "company_id": company.id,
            "raw_events_total": recon["raw_events_total"],
            "raw_events_processed": recon["raw_events_processed"],
            "employees_processed": recon["employees_processed"],
            "successful_records": recon["successful_records"],
            "failed_records": recon["failed_records"],
            "unmatched_events": recon["unmatched_events"],
        }

    @api.model
    def finalize_previous_day(self, company=None, now=None):
        """Finalize the previous company-local calendar day."""
        company = company or self.env.company
        local_date = self._previous_day(company, now)
        return self.finalize_date(company, local_date, now=now)

    @api.model
    def _cron_finalize_previous_day(self):
        """Cron entry point — finalize yesterday (company timezone).

        The date boundary is computed inside ``finalize_date`` using the
        company timezone, so this is safe regardless of the server clock.
        """
        try:
            result = self.finalize_previous_day()
            _logger.info(
                "Attendance finalization: %s — %s",
                result["date"], result["status"],
            )
            return result
        except Exception:
            _logger.exception("Attendance finalization cron failed")
            return {"status": "error", "date": None, "message": "cron crashed"}
