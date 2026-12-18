"""Common attendance reconciliation layer.

Turns raw ``attendance.device.log`` punches (``source == "middleware_api"``)
into ``hr.attendance`` records — ONE record per employee per company-local
calendar day.

This is the single reusable business rule that sits between the raw audit
log and ``hr.attendance``::

    attendance.device.log
        └── attendance.reconciliation
                ├── _derive_day_structure()   (delegated to sync.service)
                └── _settle_employee_day()    (create/update/promote/unlink)
        └── hr.attendance
                └── attendance.calculation.engine

Two callers share it:

- **Historical finalization** (``reconcile_date``) — settles a *past* day with
  ``finalization_date`` set.
- **Live TODAY** (``reconcile_live`` / ``reconcile_employee_day(finalize=False)``)
  — settles the *current* company-local day into a provisional record (no
  ``finalization_date``) as raw events stream in.

The actual algorithms are NOT reimplemented here: day-structure derivation
lives in ``attendance.sync.service._derive_day_structure`` and settlement
lives in ``_settle_employee_day`` below.

The break derivation was REMOVED: new settlements always carry
``break_minutes = 0``.  Legacy records keep whatever break minutes were
stored before the removal, and the engine still subtracts that stored value
when recomputing them.
"""

import logging

from odoo import api, models

_logger = logging.getLogger(__name__)


class AttendanceReconciliation(models.AbstractModel):
    _name = "attendance.reconciliation"
    _description = "Common Attendance Reconciliation Layer"

    # ══════════════════════════════════════════════════════════════════════
    # Day structure — delegated to the single rule in attendance.sync.service
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _derive_day_structure(self, logs):
        """Derive ``(check_in, check_out, break_minutes)`` from a day's punches.

        Delegates to ``attendance.sync.service._derive_day_structure`` so there
        is exactly ONE day-structure rule (first punch → check_in, last punch →
        check_out, break always 0 — the break derivation was removed).
        """
        return self.env["attendance.sync.service"]._derive_day_structure(logs)

    # ══════════════════════════════════════════════════════════════════════
    # Settlement — one hr.attendance per employee per local day
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _settle_employee_day(self, employee, local_date, check_in, check_out,
                             break_minutes, start_utc, end_utc, finalize=True,
                             collapsed_times=None):
        """Create/update the ``hr.attendance`` record for one employee/day.

        Idempotent: we look for the record by ``finalization_date`` first
        (historical), then by the check-in falling inside the local-day window,
        and update it in place.  Raw punches are never deleted.

        ``finalize=True`` (historical finalization) keys the record by
        ``finalization_date``, writes through the ``_usl_finalization`` bypass
        and consolidates duplicate provisional records.  ``finalize=False``
        (live TODAY) produces a *provisional* record — no ``finalization_date``
        — so the day stays live and is settled later by finalization; it never
        unlinks another provisional record (e.g. a manual check-in).

        ``collapsed_times`` (optional) are the punch times double-read
        collapsing dropped for this day.  When the existing record's
        ``check_out`` is one of them — i.e. it was derived by an earlier
        pre-dedup reconciliation from a punch now known to be a double-read —
        it is retracted so the day stays open for the real check-out.  A
        ``check_out`` widened/approved through any other path is never
        touched (the no-shrink merge below still applies).

        ``break_minutes`` is accepted for call-signature stability but is NO
        LONGER WRITTEN — the break derivation was removed, so new records
        keep the field default (0) and legacy records keep their stored
        value, which the engine still honours when recomputing them.
        """
        Attendance = self.env["hr.attendance"].sudo()

        existing = Attendance.browse()
        if finalize:
            existing = Attendance.search([
                ("employee_id", "=", employee.id),
                ("finalization_date", "=", local_date),
            ], limit=1)
        if not existing:
            # A live/provisional record may already exist for the day (from an
            # earlier live reconciliation or the legacy live path) — promote it
            # rather than duplicating.
            existing = Attendance.search([
                ("employee_id", "=", employee.id),
                ("check_in", ">=", start_utc),
                ("check_in", "<", end_utc),
            ], order="check_in asc", limit=1)

        vals = {}
        if finalize:
            vals["finalization_date"] = local_date
        if check_in:
            vals["check_in"] = check_in
        if check_out:
            vals["check_out"] = check_out
        elif (
            collapsed_times and existing and existing.check_out
            and existing.check_out in collapsed_times
        ):
            # The stored check-out was derived from a punch that double-read
            # collapsing now classifies as a duplicate of the previous one —
            # retract it (the real check-out has not happened yet).  This is
            # the ONLY path that ever clears a stored check-out, and it fires
            # solely on an exact match with a collapsed punch time.
            vals["check_out"] = False

        if existing:
            # An approved Manual Attendance Request may already have WIDENED
            # the day beyond the raw punch extremes — the approval path merges
            # earliest-in / latest-out into the existing record.  Settlement
            # must never shrink those times back to the device punches: merge
            # the same way, so the nightly job and live reconciliation keep
            # approved manual times intact.
            if check_in and existing.check_in and existing.check_in < check_in:
                vals["check_in"] = existing.check_in
            if check_out and existing.check_out and existing.check_out > check_out:
                vals["check_out"] = existing.check_out
            # Settlement is authoritative (it re-derives the day from the raw
            # device log and manages its own dedup), so bypass the raw
            # UTC-overlap validity check — a company-local day's check_in can
            # legitimately precede the previous day's check_out in UTC.
            existing.with_context(_usl_finalization=True).write(vals)
            settled = existing
        else:
            # Always bypass the day-based UTC-date merge (which buckets by the
            # UTC date of check_in and would split a company-local day across
            # midnight).  For live TODAY we re-fire the UI notification the
            # bypass skips, so the dashboard still updates in real time.
            settled = Attendance.with_context(_usl_finalization=True).create(
                dict(vals, employee_id=employee.id))
            if not finalize:
                changed = ["check_in"] if not check_out else ["check_in", "check_out"]
                settled._notify_attendance_change(settled, changed_fields=changed)

        if not finalize:
            return settled

        # A settled day that stays open (no check-out) must durably store
        # its final status.  The settlement write above may be a no-op
        # (same values), which would leave the punch-time status behind —
        # so the stored engine field is explicitly re-marked.  For a past
        # day the current time is past the missing-checkout threshold, so
        # the recompute stores ``missing_checkout``; if a device
        # check-out is reconciled later, that write recomputes it again.
        if not settled.check_out:
            self.env.add_to_compute(
                settled._fields["attendance_status"], settled)

        # Consolidate (historical only): any *other* provisional

        # Consolidate (historical only): any *other* provisional
        # (non-finalized) record in the same local-day window for this
        # employee is a duplicate produced by the legacy live path's UTC-date
        # bucketing.  Their raw source remains in ``attendance.device.log``.
        others = Attendance.search([
            ("employee_id", "=", employee.id),
            ("check_in", ">=", start_utc),
            ("check_in", "<", end_utc),
            ("finalization_date", "=", False),
            ("id", "!=", settled.id),
        ])
        if others:
            others.unlink()

        return settled

    # ══════════════════════════════════════════════════════════════════════
    # Reconciliation entry points
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def reconcile_employee_day(self, employee, local_date, start_utc, end_utc,
                               finalize=True):
        """Reconcile one employee's middleware punches for *local_date* into a
        single ``hr.attendance`` record.

        ``finalize=True`` settles a finalized record (``finalization_date``
        set); ``finalize=False`` produces a live/provisional record for TODAY.

        Returns the record (or an empty ``hr.attendance`` recordset when the
        employee has no middleware punches inside the window).
        """
        Log = self.env["attendance.device.log"].sudo()
        logs = Log.search([
            ("source", "=", "middleware_api"),
            ("employee_id", "=", employee.id),
            ("punch_time", ">=", start_utc),
            ("punch_time", "<", end_utc),
        ], order="punch_time asc")
        if not logs:
            return self.env["hr.attendance"]

        check_in, check_out, break_minutes, collapsed = self.env[
            "attendance.sync.service"]._derive_day_structure_ex(logs)
        return self._settle_employee_day(
            employee, local_date, check_in, check_out, break_minutes,
            start_utc, end_utc, finalize=finalize, collapsed_times=collapsed)

    @api.model
    def reconcile_live(self, logs, now=None):
        """Reconcile TODAY (provisional) for the employees present in *logs*.

        Live path: after raw middleware events are persisted to
        ``attendance.device.log``, this settles the affected employees' *today*
        into provisional ``hr.attendance`` (no ``finalization_date``).  Only
        today's events are reconciled — historical events are left for the
        finalization job.  Targeted (employee × today) and idempotent, so a
        burst of punches for the same employee reconciles once per batch.

        :param logs: recordset of newly-stored ``attendance.device.log`` rows.
        :param now:  optional datetime for deterministic tests (today).
        :returns: number of employees reconciled.
        """
        Fin = self.env["usl.attendance.finalization.service"]
        company = self.env.company
        today = Fin._local_today(company, now)
        start_utc, end_utc = Fin._day_utc_window(company, today)

        employees = set()
        for log in logs:
            if not log.employee_id or not log.punch_time:
                continue
            if start_utc <= log.punch_time < end_utc:
                employees.add(log.employee_id)

        for employee in employees:
            self.reconcile_employee_day(
                employee, today, start_utc, end_utc, finalize=False)
        return len(employees)

    @api.model
    def reconcile_date(self, local_date, start_utc, end_utc):
        """Reconcile every employee's middleware punches inside the UTC window
        ``[start_utc, end_utc)`` for *local_date*.

        Only ``source == "middleware_api"`` events are considered (the legacy
        ``api_pull`` path reconciles through ``attendance.sync.service``).
        Unmatched events (no ``employee_id``) are skipped and reported — they
        are never mapped to a random employee.

        Returns a summary dict ``{"raw_events_total", "raw_events_processed",
        "employees_processed", "successful_records", "failed_records",
        "unmatched_events", "errors"}``.
        """
        Log = self.env["attendance.device.log"].sudo()
        all_logs = Log.search([
            ("source", "=", "middleware_api"),
            ("punch_time", ">=", start_utc),
            ("punch_time", "<", end_utc),
        ], order="punch_time asc")

        unmatched = all_logs.filtered(lambda l: not l.employee_id)
        matched = all_logs - unmatched

        by_employee = {}
        for log in matched:
            by_employee.setdefault(log.employee_id.id, matched.browse())
            by_employee[log.employee_id.id] |= log

        Employee = self.env["hr.employee"].sudo()
        employees_processed = 0
        successful = 0
        failed = 0
        errors = []

        for emp_id, logs in by_employee.items():
            employees_processed += 1
            try:
                employee = Employee.browse(emp_id)
                check_in, check_out, break_minutes, collapsed = self.env[
                    "attendance.sync.service"]._derive_day_structure_ex(logs)
                self._settle_employee_day(
                    employee, local_date, check_in, check_out, break_minutes,
                    start_utc, end_utc, collapsed_times=collapsed)
                successful += 1
            except Exception as exc:
                failed += 1
                errors.append("employee %s: %s" % (emp_id, exc))
                _logger.exception(
                    "Reconciliation failed for employee %s on %s",
                    emp_id, local_date)

        return {
            "raw_events_total": len(all_logs),
            "raw_events_processed": len(matched),
            "employees_processed": employees_processed,
            "successful_records": successful,
            "failed_records": failed,
            "unmatched_events": len(unmatched),
            "errors": errors,
        }
