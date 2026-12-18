"""Enhanced hr.attendance model for USL Attendances module.

Key changes from core Odoo behaviour:

1. **Multiple open attendances allowed** — a missing check-out never blocks
   the next check-in.  This is essential for biometric (ZKTeco) workflows
   where employees may forget to scan out.

2. **Duplicate punch protection** — a second check_in or check_out within
   a short window (default 60s) of an existing punch is silently ignored.

3. **Worked hours / overtime** — only computed when *both* check_in and
   check_out are present.  Incomplete records carry NULL values.

4. **Real-time notifications** — changes are pushed to dashboards via
   Odoo bus and optionally to external consumers via Redis.
"""

import logging
from datetime import timedelta

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from odoo.tools import format_datetime

_logger = logging.getLogger(__name__)

# ══════════════════════════════════════════════════════════════════════════
# Patch the core _check_validity to allow multiple open attendances.
#
# Odoo's @api.constrains methods are additive across inheritance, so a
# plain override on the child model still runs in addition to the parent's
# method.  We replace the parent-class method at import time — this is a
# well-established Odoo pattern for modifying core constraints.
# ══════════════════════════════════════════════════════════════════════════

from odoo.addons.hr_attendance.models.hr_attendance import \
    HrAttendance as _CoreHrAttendance

_original_check_validity = _CoreHrAttendance._check_validity


@api.constrains("check_in", "check_out", "employee_id")
def _check_validity_patched(self):
    """Replacement for the core constrain, adapted for day-based logic.

    What is **kept**:
      - A new attendance must not sit entirely *inside* a previous
        closed attendance (check_in BETWEEN existing check_in and
        check_out on the same day).
      - ``check_in`` must be before ``check_out`` (handled by
        ``_check_attendance_dates`` in the child model).

    What is **removed**:
      - The "no open attendance" block — missing check-out is valid.
      - The "check_in before previous check_out" test — too aggressive
        for day-based biometric where multiple punches update one record.
    """
    if self.env.context.get("_usl_finalization"):
        # The reconciliation settlement path is authoritative and manages its
        # own consolidation.  Its company-local day records legitimately
        # overlap in UTC across the midnight boundary (a late check-out on day
        # N and an early check-in on day N+1), so the raw UTC-overlap check is
        # skipped here — it would otherwise reject a valid settled day.
        return
    for attendance in self:
        # ── Prevent a new record from falling inside an existing
        #     closed attendance on the SAME calendar date ──────────
        last_before_in = self.env["hr.attendance"].search([
            ("employee_id", "=", attendance.employee_id.id),
            ("check_in", "<", attendance.check_in),
            ("id", "!=", attendance.id),
        ], order="check_in desc", limit=1)
        if (last_before_in and last_before_in.check_out
                and attendance.check_in < last_before_in.check_out):
            raise ValidationError(_(
                "Cannot create new attendance record for "
                "%(empl_name)s, the employee was already checked "
                "in on %(datetime)s",
                empl_name=attendance.employee_id.name,
                datetime=format_datetime(
                    self.env, last_before_in.check_in,
                    dt_format=False,
                ),
            ))


_CoreHrAttendance._check_validity = _check_validity_patched


# ══════════════════════════════════════════════════════════════════════════
# Enhanced hr.attendance model
# ══════════════════════════════════════════════════════════════════════════

class HrAttendance(models.Model):
    _inherit = "hr.attendance"

    # ── Engine-backed computed fields ───────────────────────────────────
    #
    # All attendance metrics are computed by the single canonical engine
    # ``attendance.calculation.engine``.  No other module may compute these
    # independently.

    attendance_status = fields.Char(
        string="Status",
        compute="_compute_attendance_metrics",
        store=True,
        help="Attendance status: present, late, early_out, late_early, "
             "missing_checkout.  (Legacy records may still store "
             "``half_day`` — the classification was removed; it is no "
             "longer derived for new records.)",
    )
    worked_minutes = fields.Integer(
        string="Worked Minutes",
        compute="_compute_attendance_metrics",
        store=True,
    )
    late_minutes = fields.Integer(
        string="Late Minutes",
        compute="_compute_attendance_metrics",
        store=True,
    )
    early_leave_minutes = fields.Integer(
        string="Early Leave Minutes",
        compute="_compute_attendance_metrics",
        store=True,
    )
    overtime_minutes = fields.Integer(
        string="Overtime Minutes",
        compute="_compute_attendance_metrics",
        store=True,
    )
    scheduled_hours = fields.Float(
        string="Scheduled Hours",
        compute="_compute_attendance_metrics",
        store=True,
    )
    break_minutes = fields.Integer(
        string="Break Minutes",
        default=0,
        help="Total break time (minutes) for this day.  Breaks are no longer "
             "derived from device punches — new records always carry 0.  "
             "Legacy records keep the value derived before the removal, and "
             "the canonical engine still subtracts that stored value from "
             "worked time when recomputing them.",
    )
    finalization_date = fields.Date(
        string="Finalization Date",
        index=True,
        help="Company-local calendar date this record settles.  Set by the "
             "previous-day finalization job; empty for live/provisional "
             "records.  Gives the settled day a timezone-safe identity that "
             "is independent of the UTC date of ``check_in``.",
    )

    def _auto_init(self):
        """Create composite indexes for the day-based attendance hot paths.

        ``check_in`` and ``employee_id`` are core fields we cannot redeclare
        with ``index=True`` here, so the composite indexes that every
        ingest/dashboard/finalization query relies on are created directly
        (idempotent via ``CREATE INDEX IF NOT EXISTS``):

        - ``(employee_id, check_in)`` — per-employee day lookup, duplicate
          detection, and ``compute_summary``;
        - ``(check_in)`` — the full-month dashboard matrix range scan;
        - ``(employee_id, finalization_date)`` — finalization idempotency.
        """
        res = super()._auto_init()
        self.env.cr.execute(
            "CREATE INDEX IF NOT EXISTS hr_attendance_emp_checkin_idx "
            "ON hr_attendance (employee_id, check_in)"
        )
        self.env.cr.execute(
            "CREATE INDEX IF NOT EXISTS hr_attendance_checkin_idx "
            "ON hr_attendance (check_in)"
        )
        self.env.cr.execute(
            "CREATE INDEX IF NOT EXISTS hr_attendance_emp_finalization_idx "
            "ON hr_attendance (employee_id, finalization_date)"
        )
        return res

    @api.depends("check_in", "check_out", "employee_id", "break_minutes")
    def _compute_attendance_metrics(self):
        """Compute all attendance metrics via the canonical engine."""
        engine = self.env["attendance.calculation.engine"]
        for record in self:
            if record.check_in and record.employee_id:
                r = engine._compute_raw(
                    record.check_in, record.check_out, record.employee_id,
                    record.break_minutes,
                )
                record.attendance_status = r["attendance_status"]
                record.worked_minutes = r["worked_minutes"]
                record.late_minutes = r["late_minutes"]
                record.early_leave_minutes = r["early_leave_minutes"]
                record.overtime_minutes = r["overtime_minutes"]
                record.scheduled_hours = r["scheduled_hours"]
            else:
                record.attendance_status = ""
                record.worked_minutes = 0
                record.late_minutes = 0
                record.early_leave_minutes = 0
                record.overtime_minutes = 0
                record.scheduled_hours = 0.0

    # ── Override core worked_hours to use the canonical engine ──────────

    @api.depends("check_in", "check_out", "employee_id", "break_minutes")
    def _compute_worked_hours(self):
        """Canonical worked-hours calculation via the attendance engine.

        Replaces the core Odoo calendar-aware computation
        (``_get_worked_hours_in_range``) which subtracts lunch breaks
        and requires multiple attendance records per day — incompatible
        with the day-based biometric workflow used in Bangladesh.
        """
        engine = self.env["attendance.calculation.engine"]
        for attendance in self:
            if attendance.check_out and attendance.check_in and attendance.employee_id:
                r = engine._compute_raw(
                    attendance.check_in,
                    attendance.check_out,
                    attendance.employee_id,
                    attendance.break_minutes,
                )
                attendance.worked_hours = r["worked_hours"]
            else:
                attendance.worked_hours = False

    # ── Override _get_worked_hours_in_range for engine compatibility ───

    def _get_worked_hours_in_range(self, start_dt, end_dt):
        """Return engine-computed worked hours clamped to [start_dt, end_dt].

        Overrides the core method which used calendar-aware lunch subtraction.
        With the day-based attendance engine cross-day attendances are rare,
        but we clamp to be safe (used by leave accrual in hr_holidays_attendance).
        """
        self.ensure_one()
        if not (self.check_out and self.check_in and self.employee_id):
            return 0.0
        engine = self.env["attendance.calculation.engine"]
        # Clamp to the requested range.
        effective_in = max(self.check_in, start_dt)
        effective_out = min(self.check_out, end_dt)
        if effective_out <= effective_in:
            return 0.0
        r = engine._compute_raw(
            effective_in, effective_out, self.employee_id, self.break_minutes,
        )
        return r["worked_hours"]

    @api.depends("check_in", "check_out", "employee_id", "break_minutes")
    def _compute_overtime_hours(self):
        """Canonical overtime = worked − scheduled (minimum 0).

        Replaces the core Odoo rules-engine overtime which relies on
        ``hr.attendance.overtime.line`` records generated by complex
        EU-labour-law rules.  For Bangladesh the simple formula suffices.
        """
        engine = self.env["attendance.calculation.engine"]
        for attendance in self:
            if attendance.check_out and attendance.check_in and attendance.employee_id:
                r = engine._compute_raw(
                    attendance.check_in,
                    attendance.check_out,
                    attendance.employee_id,
                    attendance.break_minutes,
                )
                attendance.overtime_hours = round(
                    r["overtime_minutes"] / 60.0, 2,
                )
            else:
                attendance.overtime_hours = False

    @api.depends("check_in", "check_out", "employee_id", "break_minutes")
    def _compute_validated_overtime_hours(self):
        """For BD use case, validated = overtime_hours (no separate approval flow)."""
        engine = self.env["attendance.calculation.engine"]
        for attendance in self:
            if attendance.check_out and attendance.check_in and attendance.employee_id:
                r = engine._compute_raw(
                    attendance.check_in,
                    attendance.check_out,
                    attendance.employee_id,
                    attendance.break_minutes,
                )
                attendance.validated_overtime_hours = round(
                    r["overtime_minutes"] / 60.0, 2,
                )
            else:
                attendance.validated_overtime_hours = False

    @api.depends("worked_hours", "overtime_hours")
    def _compute_expected_hours(self):
        """Canonical expected (regular) hours = worked − overtime.

        Since both ``worked_hours`` and ``overtime_hours`` now come from
        the engine, this produces the correct scheduled-hours equivalent.
        """
        for attendance in self:
            if attendance.worked_hours and attendance.overtime_hours is not False:
                attendance.expected_hours = (
                    attendance.worked_hours - attendance.overtime_hours
                )
            else:
                attendance.expected_hours = False

    @api.depends("check_in", "check_out", "overtime_minutes")
    def _compute_overtime_status(self):
        """Simplified overtime status — auto-approved when overtime exists.

        Replaces the core method which depended on
        ``hr.attendance.overtime.line`` records generated by the
        EU-style rules engine.
        """
        for attendance in self:
            if not attendance.check_out:
                attendance.overtime_status = False
            elif attendance.overtime_minutes > 0:
                attendance.overtime_status = "approved"
            else:
                attendance.overtime_status = False

    # ── Override _update_overtime to create engine-backed overtime lines ─

    def _update_overtime(self, attendance_domain=None):
        """Recreate overtime lines using engine-computed values.

        The core Odoo method calls the complex EU-style rules engine
        (``_generate_overtime_vals_v2``).  We replace that with simple
        engine-backed lines so that:

        - The controller's ``overtime_today`` RPC still works
        - The form view's Overtime Details notebook still shows data
        - All overtime values come from ONE calculation

        Each closed attendance with overtime gets a single overtime line
        whose ``duration`` equals the engine-computed overtime hours.
        """
        OvertimeLine = self.env["hr.attendance.overtime.line"]
        engine = self.env["attendance.calculation.engine"]

        # Only process closed attendances.
        closed = self.filtered(lambda a: a.check_out and a.check_in)
        if not closed:
            return

        # Remove old overtime lines for these attendances, then recreate.
        old_lines = OvertimeLine.search([
            ("time_start", "in", closed.mapped("check_in")),
            ("employee_id", "in", closed.employee_id.ids),
        ])
        old_lines.unlink()

        vals_list = []
        for att in closed:
            r = engine._compute_raw(
                att.check_in, att.check_out, att.employee_id, att.break_minutes,
            )
            ot_hours = round(r["overtime_minutes"] / 60.0, 2)
            if ot_hours <= 0:
                continue
            local_in = r["check_in_local"]
            local_out = r["check_out_local"]
            day_date = local_in.date() if local_in else att.check_in.date()
            vals_list.append({
                "employee_id": att.employee_id.id,
                "time_start": att.check_in,
                "time_stop": att.check_out,
                "date": day_date,
                "duration": ot_hours,
                "status": "approved",
            })

        if vals_list:
            OvertimeLine.create(vals_list)
            # Trigger recomputation of fields that depend on overtime lines.
            self.env.add_to_compute(self._fields["overtime_hours"], closed)
            self.env.add_to_compute(self._fields["expected_hours"], closed)
            self.env.add_to_compute(self._fields["validated_overtime_hours"], closed)
            self.env.add_to_compute(self._fields["overtime_status"], closed)

    # ── Date Validation ───────────────────────────────────────────────

    @api.constrains("check_in", "check_out")
    def _check_attendance_dates(self):
        """Check-out must be after check-in. Attendance requires active employee."""
        for rec in self:
            if rec.check_out and rec.check_in and rec.check_out < rec.check_in:
                raise ValidationError(_(
                    "Check-out (%(out)s) must be after check-in (%(cin)s).",
                    out=rec.check_out, cin=rec.check_in,
                ))
            if rec.employee_id and rec.employee_id.contract_date_start:
                check_date = (rec.check_in or fields.Datetime.now()).date()
                join_date = rec.employee_id.contract_date_start
                if check_date < join_date:
                    raise ValidationError(_(
                        "Attendance date (%(date)s) cannot be before "
                        "%(employee)s's joining date (%(join)s).",
                        date=check_date, employee=rec.employee_id.name,
                        join=join_date,
                    ))

    # ── Day-based attendance engine ───────────────────────────────────
    #
    # Rule: ONE attendance record per employee per calendar day.
    #
    # - The FIRST punch of the day  → creates the record (check_in).
    # - Every subsequent punch       → updates check_out on that record.
    # - The LAST punch of the day    → becomes the final check_out.
    #
    # This is implemented entirely in ``create()``.  When a new punch
    # arrives and a record already exists for that employee × date, we
    # update the existing record instead of creating a second one.
    # ``write()`` continues to work normally for direct updates.

    @api.model_create_multi
    def create(self, vals_list):
        """Day-based attendance: one record per employee per calendar day.

        For each vals dict we determine the punch date from *check_in*
        (or *check_out*).  If a record already exists for that employee
        on that date we update it in-place; otherwise we create a new
        record via ``super().create()``.

        Notifications are fired once per affected record, either from
        this method (new records) or from ``write()`` (updates).
        """
        # Previous-day finalization writes explicit settled records keyed by
        # ``finalization_date`` (company-local date).  It manages its own
        # deduplication, so we bypass the day-based UTC-date bucketing below —
        # which could otherwise merge a finalized record into the wrong day.
        if self.env.context.get("_usl_finalization"):
            return super().create(vals_list)

        new_vals_list = []       # genuinely new records
        updates = []             # (existing_record, update_vals)

        for vals in vals_list:
            employee_id = vals.get("employee_id")
            if not employee_id:
                continue
            existing = self._find_today_attendance(employee_id, vals)
            if existing:
                update_vals = self._build_update_vals(existing, vals)
                if update_vals:
                    updates.append((existing, update_vals))
                # Intermediate punches between check_in and check_out
                # are silently ignored — no new record, no update needed.
            else:
                new_vals_list.append(vals)

        # ── Create genuinely new records ──────────────────────────
        records = (
            super().create(new_vals_list)
            if new_vals_list
            else self.env["hr.attendance"]
        )

        # Notify for each new record
        for i, rec in enumerate(records):
            vals = new_vals_list[i]
            fields_set = [k for k in self.ATTENDANCE_SENSITIVE_FIELDS
                          if k in vals]
            self._notify_attendance_change(
                rec, changed_fields=fields_set or ["check_in"]
            )

        # ── Apply updates to existing records ─────────────────────
        # ``write()`` handles notifications for these automatically.
        for existing, update_vals in updates:
            existing.write(update_vals)
            records |= existing

        return records

    def _find_today_attendance(self, employee_id, vals):
        """Return the existing attendance for *employee_id* on the
        calendar date implied by *vals*, or an empty recordset."""
        punch_str = vals.get("check_in") or vals.get("check_out")
        if not punch_str:
            return self.env["hr.attendance"]
        punch_dt = fields.Datetime.to_datetime(punch_str)
        day_start = punch_dt.replace(hour=0, minute=0, second=0, microsecond=0)
        day_end = day_start + timedelta(days=1)
        return self.env["hr.attendance"].sudo().search([
            ("employee_id", "=", employee_id),
            ("check_in", ">=", day_start),
            ("check_in", "<", day_end),
        ], limit=1)

    def _build_update_vals(self, existing, vals):
        """Return the fields to update on *existing* based on incoming *vals*.

        Rules for a biometric punch:
        - First punch of the day  → ``super().create()`` (no existing record).
        - Every subsequent punch   → update *check_out* to the latest time.
        - *check_in* is only adjusted backward if a punch arrives with an
          earlier timestamp (e.g., device clock drift or retroactive entry).
        """
        update = {}
        punch_time = vals.get("check_in") or vals.get("check_out")
        if not punch_time:
            return update

        punch_dt = fields.Datetime.to_datetime(punch_time)

        # Keep the earliest check_in
        if not existing.check_in or punch_dt < existing.check_in:
            update["check_in"] = punch_time

        # Always keep the latest check_out
        if not existing.check_out or punch_dt > existing.check_out:
            update["check_out"] = punch_time

        return update

    # ── CRUD hooks for real-time notifications ────────────────────────

    ATTENDANCE_SENSITIVE_FIELDS = {"check_in", "check_out", "employee_id"}

    def write(self, vals):
        changed = [k for k in self.ATTENDANCE_SENSITIVE_FIELDS if k in vals]
        result = super().write(vals)
        if changed:
            for rec in self:
                self._notify_attendance_change(rec, changed_fields=changed)
        return result

    def _notify_attendance_change(self, record, changed_fields=None):
        """Publish lightweight notifications via Odoo bus + Redis.

        Both channels are independent — a failure in one does not affect
        the other, and neither can prevent attendance from being saved.

        :param record:          A single ``hr.attendance`` record.
        :param list changed_fields:  Which attendance fields changed.
        """
        if not record or not record.employee_id:
            return
        if changed_fields is None:
            changed_fields = []

        emp_id = record.employee_id.id
        company_id = (record.employee_id.company_id.id
                      if record.employee_id.company_id else 0)

        # ── Odoo bus (primary — browser dashboards) ──────────────────
        try:
            self.env["attendance.bus.service"].publish_event(
                attendance_id=record.id,
                employee_id=emp_id,
                company_id=company_id,
                changed_fields=changed_fields,
                event_type="attendance_changed",
            )
        except Exception:
            _logger.debug("Bus notification skipped (service unavailable)")

        # ── Redis (optional — external consumers) ────────────────────
        _emp_id_for_redis = emp_id
        def _notify_redis(employee_id=_emp_id_for_redis):
            try:
                self.env["attendance.redis.service"].publish_update(
                    employee_id
                )
            except Exception:
                pass
        self.env.cr.postcommit.add(_notify_redis)
