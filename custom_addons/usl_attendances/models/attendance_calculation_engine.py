"""Canonical Attendance Calculation Engine.

This is the SINGLE AUTHORITATIVE source for all attendance time calculations
in the ERP.  Every screen, dashboard, report, payroll computation, API response,
and chatter message MUST use this engine.  No other module may independently
compute worked_hours, overtime, late_minutes, early_leave_minutes, or
attendance_status.

Architecture
------------

::

    check_in (UTC naive datetime)
    check_out (UTC naive datetime, nullable)
    employee_id
    ───────────────────────────
            ↓
    attendance.calculation.engine
            ↓
    ───────────────────────────
    {
        worked_hours: float,
        scheduled_hours: float,
        late_minutes: int,
        early_leave_minutes: int,
        overtime_minutes: int,
        attendance_status: str,
        …
    }

All calculations are done in the **company's timezone** as defined by the
employee's resource calendar.  Odoo stores datetimes as naive UTC — this
engine localizes before any arithmetic.  No browser timezone is ever used.

Configuration Sources
--------------------

- **Scheduled hours, timezone, working days, start/end times**:
  ``resource.calendar`` (employee's or company's).  This is Odoo's native
  scheduling mechanism — no duplicate fields are added here.

- **Grace periods**:
  ``res.company.attendance_late_grace_minutes`` /
  ``res.company.attendance_early_leave_grace_minutes``.

- **Missing-checkout buffer**:
  ``res.company.attendance_missing_checkout_buffer_minutes`` — an open
  attendance (check-in without check-out) only becomes ``missing_checkout``
  once the scheduled end + this buffer has actually passed.

Usage
-----

Single record::

    result = self.env["attendance.calculation.engine"].compute(attendance)

Batch (dashboard / reports)::

    results = self.env["attendance.calculation.engine"].compute_batch(attendances)

Aggregate summary (payroll)::

    summary = self.env["attendance.calculation.engine"].compute_summary(
        employee, date_from, date_to
    )
"""

import logging
from datetime import datetime, time, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo import api, fields, models

_logger = logging.getLogger(__name__)


class AttendanceCalculationEngine(models.AbstractModel):
    _name = "attendance.calculation.engine"
    _description = "Canonical Attendance Calculation Engine"

    # Attribute name under which the per-request scheduled-times memo is
    # stashed on the cursor (see _get_scheduled_times).
    _SCHEDULED_TIMES_CACHE_ATTR = "_usl_attendances_scheduled_times"

    # ══════════════════════════════════════════════════════════════════════
    # Timezone helpers
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _resolve_timezone(self, employee):
        """Return a pytz timezone for *employee*.

        Resolution order:
        1. Company's resource calendar timezone
        2. Employee's resource calendar timezone
        3. employee.tz
        4. ``"UTC"`` (last resort)
        """
        if not employee:
            return pytz_utc
        tz_name = None

        # Company calendar takes priority — company-wide policy.
        company_cal = (
            employee.company_id.resource_calendar_id
            if employee.company_id else None
        )
        if company_cal and company_cal.tz:
            tz_name = company_cal.tz

        if not tz_name:
            emp_cal = employee.resource_calendar_id
            if emp_cal and emp_cal.tz:
                tz_name = emp_cal.tz

        if not tz_name:
            tz_name = employee.tz

        if not tz_name:
            tz_name = "UTC"

        try:
            return pytz_timezone(tz_name)
        except Exception:
            _logger.warning(
                "Unrecognised timezone '%s' for employee %s — falling back to UTC",
                tz_name, employee.name,
            )
            return pytz_utc

    @api.model
    def _utc_to_local(self, utc_dt, employee):
        """Convert a naive UTC datetime to a timezone-aware datetime
        in the employee's calendar timezone.

        Returns a timezone-aware datetime, or ``None`` if *utc_dt* is falsy.
        """
        if not utc_dt:
            return None
        tz = self._resolve_timezone(employee)
        try:
            return pytz_utc.localize(utc_dt).astimezone(tz)
        except Exception:
            return utc_dt.astimezone(tz) if hasattr(utc_dt, "astimezone") else utc_dt

    # ══════════════════════════════════════════════════════════════════════
    # Scheduled hours lookup — from resource.calendar ONLY
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _get_calendar(self, employee):
        """Return the effective resource calendar for *employee*.

        Resolution order:
        1. Company's resource calendar (company-wide policy)
        2. Employee's resource calendar (individual override)

        Returns ``None`` if neither is configured.
        """
        if employee.company_id and employee.company_id.resource_calendar_id:
            return employee.company_id.resource_calendar_id
        return employee.resource_calendar_id

    @api.model
    def _get_scheduled_times(self, employee, local_check_in):
        """Return ``(scheduled_hours, start_time, end_time)`` for the
        calendar date of *local_check_in*.

        Reads **exclusively** from the employee's resource calendar (or the
        company's as fallback).  There are NO hardcoded defaults — if no
        calendar is configured, returns zeros and logs a warning.

        Request-batched: the result is memoized per transaction on the
        cursor, keyed by ``(calendar id, timezone name, local date)`` —
        every input the computation reads.  An employees × days loop
        therefore costs at most (#distinct calendars × #distinct
        timezones × #days) calendar-interval computations instead of one
        per (employee, day).  The memo never outlives the request, so
        calendar edits apply to the next request and punch-driven
        recomputation stays real-time.

        :param employee:        ``hr.employee`` record
        :param local_check_in:  Timezone-aware datetime in the calendar's
                                timezone
        :rtype: tuple[float, datetime.time, datetime.time]
        """
        calendar = self._get_calendar(employee)
        if not calendar:
            # Unconfigured calendar: keep the exact uncached behaviour
            # (per-call warning, zeros, local_check_in never touched).
            return self._get_scheduled_times_uncached(employee, local_check_in)
        day_date = local_check_in.date()
        tz = self._resolve_timezone(employee)
        cr = self.env.cr
        cache = getattr(cr, self._SCHEDULED_TIMES_CACHE_ATTR, None)
        if cache is None:
            cache = {}
            setattr(cr, self._SCHEDULED_TIMES_CACHE_ATTR, cache)
        key = (calendar.id, str(tz), day_date)
        if key not in cache:
            cache[key] = self._get_scheduled_times_uncached(
                employee, local_check_in)
        return cache[key]

    @api.model
    def _get_scheduled_times_uncached(self, employee, local_check_in):
        """Compute ``(scheduled_hours, start_time, end_time)`` for the
        calendar date of *local_check_in* — the body behind the
        request-batched :meth:`_get_scheduled_times` front door.

        Reads **exclusively** from the employee's resource calendar (or the
        company's as fallback).  There are NO hardcoded defaults — if no
        calendar is configured, returns zeros and logs a warning.
        """
        calendar = self._get_calendar(employee)
        if not calendar:
            _logger.warning(
                "No resource calendar configured for employee %s "
                "(company %s).  Scheduled hours will be zero.",
                employee.name,
                employee.company_id.name if employee.company_id else "?",
            )
            return 0.0, time(0, 0), time(0, 0)

        day_date = local_check_in.date()
        tz = self._resolve_timezone(employee)

        # Build UTC-aware boundaries for the full calendar day.
        day_start_local = tz.localize(
            datetime.combine(day_date, datetime.min.time()))
        day_end_local = tz.localize(
            datetime.combine(day_date, datetime.max.time()))
        day_start_utc = day_start_local.astimezone(pytz_utc)
        day_end_utc = day_end_local.astimezone(pytz_utc)

        try:
            intervals = calendar._attendance_intervals_batch(
                day_start_utc, day_end_utc, tz=tz,
            )
            work_intervals = intervals.get(False, [])
            if work_intervals:
                total_seconds = sum(
                    (end - start).total_seconds()
                    for start, end, _ in work_intervals
                )
                scheduled_hours = total_seconds / 3600.0

                local_ends = []
                for start, end, _ in work_intervals:
                    local_ends.append((
                        start.astimezone(tz).timetz(),
                        end.astimezone(tz).timetz(),
                    ))
                start_time = min(e[0] for e in local_ends)
                end_time = max(e[1] for e in local_ends)
                return scheduled_hours, start_time, end_time
        except Exception:
            _logger.warning(
                "Calendar interval lookup failed for employee %s "
                "(calendar %s)",
                employee.name, calendar.name, exc_info=True,
            )

        # Calendar exists but produced no intervals for this date
        # (e.g. a non-working day).
        return 0.0, time(0, 0), time(0, 0)

    # ══════════════════════════════════════════════════════════════════════
    # Grace periods — from res.company
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _get_grace_periods(self, employee):
        """Return ``(late_grace_minutes, early_leave_grace_minutes)``
        from the employee's company configuration."""
        company = employee.company_id
        late = (
            company.attendance_late_grace_minutes
            if company and hasattr(company, "attendance_late_grace_minutes")
            else 0
        )
        early = (
            company.attendance_early_leave_grace_minutes
            if company and hasattr(company, "attendance_early_leave_grace_minutes")
            else 0
        )
        return late, early

    @api.model
    def _get_missing_checkout_buffer(self, employee):
        """Return the missing-checkout buffer (minutes) from the
        employee's company configuration."""
        company = employee.company_id
        if company and hasattr(company, "attendance_missing_checkout_buffer_minutes"):
            return int(company.attendance_missing_checkout_buffer_minutes or 0)
        return 0

    @api.model
    def _missing_checkout_due(self, employee, local_check_in,
                              sched_start, sched_end):
        """Return ``True`` when an open attendance (no check-out) has
        passed the point where Missing Checkout may be flagged.

        The threshold is **scheduled end + company buffer**, evaluated in
        the employee's calendar timezone against the current wall-clock
        time — never just "check_out is empty on today's record".

        - Scheduled day (start & end known): end on the check-in's local
          date, +1 day when the shift crosses midnight (end ≤ start).
        - No schedule for that day (unconfigured calendar, or a punch on
          a non-working day): the day counts as over only once its local
          date has fully passed — MC after local midnight.
        """
        tz = self._resolve_timezone(employee)
        now_local = datetime.now(tz)

        day = local_check_in.date()
        start_minutes = sched_start.hour * 60 + sched_start.minute
        end_minutes = sched_end.hour * 60 + sched_end.minute
        if start_minutes > 0 and end_minutes > 0:
            # ``timetz()`` keeps tzinfo — strip it: the threshold is
            # built naive, then localized in the calendar timezone.
            end_dt = datetime.combine(
                day, sched_end.replace(tzinfo=None))
            if end_minutes <= start_minutes:
                # Night shift — the scheduled end falls on the next day.
                end_dt += timedelta(days=1)
            threshold = tz.localize(end_dt) + timedelta(
                minutes=self._get_missing_checkout_buffer(employee))
            threshold = tz.normalize(threshold)
        else:
            # No scheduled times: fall back to the end of the local day.
            threshold = tz.localize(
                datetime.combine(day + timedelta(days=1), time.min))

        return now_local >= threshold

    # ══════════════════════════════════════════════════════════════════════
    # Core calculation
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _compute_raw(self, check_in, check_out, employee, break_minutes=0):
        """Return a dict of all raw computed values for one attendance.

        This is the **only** method that performs time arithmetic.  Every
        other public method delegates here.

        :param check_in:  Naive UTC datetime (Odoo stored value).
        :param check_out: Naive UTC datetime or ``None``.
        :param employee:  ``hr.employee`` record (used for TZ + calendar).
        :param break_minutes:  Total break time in minutes.  Subtracted
            from the worked duration so ``worked_hours`` reflects net
            IN→OUT time.  No longer *derived* from device punches — only
            values already stored on legacy records (or set manually) are
            honoured, so historical records keep their computed hours;
            new records carry ``0`` and count the full IN→OUT duration.
        :rtype: dict
        """
        break_minutes = int(break_minutes or 0)
        result = {
            "worked_minutes": 0,
            "worked_hours": 0.0,
            "scheduled_minutes": 0,
            "scheduled_hours": 0.0,
            "scheduled_start": None,
            "scheduled_end": None,
            "late_minutes": 0,
            "early_leave_minutes": 0,
            "overtime_minutes": 0,
            "undertime_minutes": 0,
            "break_minutes": break_minutes,
            "attendance_status": "",
            "is_missing_checkout": False,
            "check_in_local": None,
            "check_out_local": None,
        }

        if not check_in or not employee:
            return result

        local_in = self._utc_to_local(check_in, employee)
        if not local_in:
            return result
        result["check_in_local"] = local_in

        local_out = self._utc_to_local(check_out, employee) if check_out else None
        result["check_out_local"] = local_out

        # ── Scheduled times (from resource.calendar ONLY) ───────────────
        sched_hours, sched_start, sched_end = self._get_scheduled_times(
            employee, local_in,
        )
        result["scheduled_hours"] = round(sched_hours, 2)
        result["scheduled_minutes"] = int(round(sched_hours * 60))
        result["scheduled_start"] = sched_start
        result["scheduled_end"] = sched_end

        # ── Grace periods ───────────────────────────────────────────────
        late_grace, early_grace = self._get_grace_periods(employee)

        # ── Worked duration (IN → OUT, minus break) ─────────────────────
        if local_out:
            delta = local_out - local_in
            worked_seconds = delta.total_seconds() - break_minutes * 60
            if worked_seconds < 0:
                worked_seconds = 0
            worked_minutes = int(round(worked_seconds / 60))
            result["worked_minutes"] = worked_minutes
            result["worked_hours"] = round(worked_minutes / 60.0, 2)
        else:
            # Open record — the day is still in progress.  Missing
            # checkout is flagged ONLY once the scheduled end + the
            # company's buffer has actually passed: an employee who has
            # checked in but not yet reached closing time is present (or
            # late), never MC.  A device check-out arriving later clears
            # the flag through the normal recompute.
            result["is_missing_checkout"] = self._missing_checkout_due(
                employee, local_in, sched_start, sched_end)

        # ── Late arrival (with grace period) ────────────────────────────
        in_time = local_in.timetz()
        in_minutes = in_time.hour * 60 + in_time.minute
        sched_start_minutes = sched_start.hour * 60 + sched_start.minute
        effective_start = sched_start_minutes + late_grace
        if sched_start_minutes > 0 and in_minutes > effective_start:
            result["late_minutes"] = in_minutes - sched_start_minutes

        # ── Early leave (with grace period) ─────────────────────────────
        if local_out:
            out_time = local_out.timetz()
            out_minutes = out_time.hour * 60 + out_time.minute
            sched_end_minutes = sched_end.hour * 60 + sched_end.minute
            effective_end = sched_end_minutes - early_grace
            if sched_end_minutes > 0 and out_minutes < effective_end:
                result["early_leave_minutes"] = sched_end_minutes - out_minutes

        # ── Overtime / undertime ────────────────────────────────────────
        worked_minutes = result["worked_minutes"]
        sched_minutes = result["scheduled_minutes"]
        if local_out and sched_minutes > 0:
            if worked_minutes > sched_minutes:
                result["overtime_minutes"] = worked_minutes - sched_minutes
            elif worked_minutes < sched_minutes:
                result["undertime_minutes"] = sched_minutes - worked_minutes

        # ── Attendance status ───────────────────────────────────────────
        result["attendance_status"] = self._derive_status(result)

        return result

    @api.model
    def _derive_status(self, computed):
        """Derive a human-readable attendance status from computed values.

        Priority order (first match wins):
        1. missing_checkout  — no check_out AND scheduled end + buffer
                               has passed (time-gated — see
                               ``_missing_checkout_due``)
        2. open record       — checked in, day not over yet: ``late`` if
                               the arrival was late, else ``present``
        3. late_early        — both late AND early leave
        4. late              — arrived after scheduled start + grace
        5. early_out         — left before scheduled end − grace
        6. present           — everything else

        NOTE: the ``half_day`` classification (worked < half of scheduled)
        was removed — short days now derive their normal late/early_out
        status.  Historical records keep their stored ``half_day`` value.
        """
        if computed["is_missing_checkout"]:
            return "missing_checkout"
        if not computed["check_out_local"]:
            # Day still in progress — worked time is not final yet, so
            # early_out cannot be judged; only the (already known)
            # lateness of the arrival is meaningful.
            return "late" if computed["late_minutes"] > 0 else "present"
        if computed["late_minutes"] > 0 and computed["early_leave_minutes"] > 0:
            return "late_early"
        if computed["late_minutes"] > 0:
            return "late"
        if computed["early_leave_minutes"] > 0:
            return "early_out"
        return "present"

    # ══════════════════════════════════════════════════════════════════════
    # Public API
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def compute(self, attendance):
        """Compute all metrics for a single attendance record.

        :param attendance:  ``hr.attendance`` record.
        :rtype: dict
        """
        attendance.ensure_one()
        return self._compute_raw(
            attendance.check_in,
            attendance.check_out,
            attendance.employee_id,
            attendance.break_minutes,
        )

    @api.model
    def compute_batch(self, attendances):
        """Compute metrics for a batch of attendance records.

        :param attendances:  ``hr.attendance`` recordset.
        :returns:  dict keyed by attendance id → computed result dict.
        """
        results = {}
        for att in attendances:
            results[att.id] = self._compute_raw(
                att.check_in, att.check_out, att.employee_id, att.break_minutes,
            )
        return results

    @api.model
    def compute_summary(self, employee, date_from, date_to):
        """Compute aggregate attendance summary for an employee over a
        date range.

        Used by payroll overtime cron and employee dashboards.

        :param employee:   ``hr.employee`` record.
        :param date_from:  ``date`` or ``datetime`` (inclusive).
        :param date_to:    ``date`` or ``datetime`` (inclusive).
        :rtype: dict
        """
        employee.ensure_one()
        if isinstance(date_from, datetime):
            date_from = date_from.date()
        if isinstance(date_to, datetime):
            date_to = date_to.date()

        dt_from = fields.Datetime.to_string(
            datetime.combine(date_from, datetime.min.time()))
        dt_to = fields.Datetime.to_string(
            datetime.combine(date_to, datetime.max.time()))

        attendances = self.env["hr.attendance"].sudo().search([
            ("employee_id", "=", employee.id),
            ("check_in", ">=", dt_from),
            ("check_in", "<=", dt_to),
        ])

        total_worked = 0.0
        total_overtime = 0.0
        total_late = 0
        total_early_leave = 0
        present_days = 0
        late_days = 0
        early_out_days = 0
        absent_days = 0

        # Group by calendar date in the employee's calendar timezone.
        tz = self._resolve_timezone(employee)
        by_date = {}
        for att in attendances:
            result = self._compute_raw(
                att.check_in, att.check_out, employee, att.break_minutes,
            )
            local_in = result["check_in_local"]
            if not local_in:
                continue
            day_key = local_in.date()
            if day_key not in by_date:
                by_date[day_key] = []
            by_date[day_key].append(result)

        # "Today" must be the employee's local calendar date, not the server's
        # UTC date — otherwise the absent/not-yet-recorded cutoff drifts by up
        # to a full day at the timezone boundary (e.g. Asia/Dhaka vs UTC).
        today = datetime.now(tz).date()
        calendar = self._get_calendar(employee)

        current = date_from
        while current <= date_to:
            # Only count working days (skip weekends, holidays, etc.)
            is_working = False
            if calendar:
                is_working = calendar._works_on_date(current)
            else:
                # No calendar: fall back to Monday–Friday
                is_working = current.weekday() < 5

            if not is_working:
                current += timedelta(days=1)
                continue

            day_results = by_date.get(current, [])
            if day_results:
                day_worked = sum(r["worked_hours"] for r in day_results)
                day_overtime = sum(r["overtime_minutes"] for r in day_results)
                day_late = max(r["late_minutes"] for r in day_results)
                day_early = max(r["early_leave_minutes"] for r in day_results)
                status = day_results[0]["attendance_status"]

                total_worked += day_worked
                total_overtime += day_overtime
                total_late += day_late
                total_early_leave += day_early
                present_days += 1
                if status in ("late", "late_early"):
                    late_days += 1
                if status in ("early_out", "late_early"):
                    early_out_days += 1
            else:
                # Only count as absent for past dates (not future).
                # A day without an attendance record that lies in the future
                # is "not yet recorded", not "absent".
                if current <= today:
                    absent_days += 1
            current += timedelta(days=1)

        return {
            "employee_id": employee.id,
            "date_from": date_from,
            "date_to": date_to,
            "total_worked_hours": round(total_worked, 2),
            "total_overtime_minutes": int(round(total_overtime)),
            "total_overtime_hours": round(total_overtime / 60.0, 2),
            "total_late_minutes": total_late,
            "total_early_leave_minutes": total_early_leave,
            "present_days": present_days,
            "late_days": late_days,
            "early_out_days": early_out_days,
            "absent_days": absent_days,
        }

    # ══════════════════════════════════════════════════════════════════════
    # Duration formatting — canonical display helpers
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def format_hours_short(self, hours_float):
        """``9.47`` → ``"09:28"``  (HH:MM, like the ``float_time`` widget)."""
        if hours_float is None or hours_float < 0:
            return "00:00"
        total_minutes = int(round(hours_float * 60))
        h, m = divmod(total_minutes, 60)
        return f"{h:02d}:{m:02d}"

    @api.model
    def format_hours_long(self, hours_float):
        """``9.47`` → ``"9h 28m"``."""
        if hours_float is None or hours_float < 0:
            return "0m"
        total_minutes = int(round(hours_float * 60))
        h, m = divmod(total_minutes, 60)
        if h and m:
            return f"{h}h {m}m"
        if h:
            return f"{h}h"
        return f"{m}m"

    @api.model
    def format_hours_decimal(self, hours_float):
        """``9.47`` → ``"9.47 h"``."""
        if hours_float is None:
            return "0.00 h"
        return f"{hours_float:.2f} h"

    @api.model
    def format_minutes_short(self, minutes):
        """``28`` → ``"28m"``, ``90`` → ``"1h 30m"``."""
        if not minutes or minutes <= 0:
            return "0m"
        if minutes < 60:
            return f"{minutes}m"
        h, m = divmod(minutes, 60)
        if m:
            return f"{h}h {m}m"
        return f"{h}h"
