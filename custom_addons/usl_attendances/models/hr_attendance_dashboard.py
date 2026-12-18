"""Attendance Dashboard — data provider for the Owl front-end.

When the system parameter ``attendance.api_url`` is set (e.g. to
``http://localhost:9000``), the dashboard sources all data from the
Mock ZKTeco Attendance API.  Otherwise it falls back to Odoo DB queries.

All time calculations are delegated to ``attendance.calculation.engine``.
This module reads engine-computed fields and aggregates them for the
dashboard UI — it does NO independent time arithmetic.
"""

import logging
import threading
import time
from calendar import monthrange
from collections import OrderedDict
from datetime import date, datetime, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo import api, fields, models
from odoo.exceptions import AccessError
from odoo.tools import config

_logger = logging.getLogger(__name__)

# TTL cache for the device filter dropdown. The options are sudo-global
# (no user/company/lang dependency — see _compute_device_filter_options),
# so the cache key is just the db name. Per-process by design: each prefork
# worker refreshes independently (<= workers x 1 recompute per TTL).
_DEVICE_FILTER_TTL_SECONDS = 45.0
_DEVICE_FILTER_CACHE = {}  # dbname -> (monotonic_ts, [options])
_DEVICE_FILTER_CACHE_LOCK = threading.Lock()

# ── Result cache for the dashboard payload / single-employee rows ────────
# Punch-driven freshness is TOKEN-driven: every settled punch commits and
# bumps the Redis ``attendance:last_update`` key (postcommit hook in
# hr.attendance), and every cache validation reads that key FRESH — a new
# punch therefore invalidates every worker's entries within milliseconds.
# The TTL below is only a backstop for mutations that do NOT bump the
# token (leave approvals, calendar edits, employee master changes).
_DASHBOARD_CACHE_TTL = 20  # seconds


class _TTLCache:
    """Tiny thread-safe LRU with external token validation and a TTL.

    An entry is valid only while the caller-supplied ``token`` (the Redis
    attendance:last_update value, read fresh per call) EQUALS the stored
    one and the TTL has not elapsed.  ``token is None`` (Redis down, key
    never set) disables both reads and writes — always compute fresh.
    """

    def __init__(self, maxsize):
        self._data = OrderedDict()
        self._lock = threading.Lock()
        self._maxsize = maxsize

    def get(self, key, token):
        with self._lock:
            entry = self._data.get(key)
            if entry is None:
                return None
            stored_token, stored_at, payload = entry
            if (token is None or stored_token is None
                    or stored_token != token
                    or time.monotonic() - stored_at > _DASHBOARD_CACHE_TTL):
                del self._data[key]
                return None
            self._data.move_to_end(key)
            return payload

    def set(self, key, token, payload):
        if token is None:
            return
        with self._lock:
            self._data[key] = (token, time.monotonic(), payload)
            self._data.move_to_end(key)
            while len(self._data) > self._maxsize:
                self._data.popitem(last=False)

    def clear(self):
        with self._lock:
            self._data.clear()


_dashboard_payload_cache = _TTLCache(maxsize=16)
_employee_row_cache = _TTLCache(maxsize=64)


class HrAttendanceDashboard(models.TransientModel):
    _name = "hr.attendance.dashboard"
    _description = "Attendance Dashboard Data Provider"

    # ══════════════════════════════════════════════════════════════════════
    # Timezone / calendar helpers — delegates to the engine
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _get_engine(self):
        return self.env["attendance.calculation.engine"]

    @api.model
    def _is_non_working_day(self, employee, d):
        """Return True if *d* is a non-working day for *employee*.

        Determined by checking whether the employee's resource calendar
        has any attendance intervals for that date.  A day with zero
        scheduled hours is a weekend or holiday.
        """
        if not employee:
            return False
        tz = self._get_engine()._resolve_timezone(employee)
        local_midnight = tz.localize(datetime.combine(d, datetime.min.time()))
        sched_hours, _start, _end = self._get_engine()._get_scheduled_times(
            employee, local_midnight,
        )
        return sched_hours <= 0

    def _live_attendance_status(self, att):
        """Return the dashboard status for one day's attendance record.

        Closed records (check-out present) use the stored engine field —
        their values are final.  OPEN records are re-derived through the
        canonical engine on every render so the cell is time-dynamic:

        - before scheduled end + missing-checkout buffer → present/late
          (an in-progress day is never MC);
        - after the threshold → ``missing_checkout``;
        - a late device check-out arriving afterwards re-closes the
          record and this flips back automatically.
        """
        if att.check_out:
            return att.attendance_status or "present"
        return self._get_engine().compute(att)["attendance_status"] or "present"

    @api.model
    def _leave_day_cell(self, leave):
        """Day-cell payload for a validated Time Off day.

        The status stays the generic ``leave`` — every existing colour,
        KPI and the ``leave`` status filter keep matching untouched.  The
        Time Off Type the request was filed under rides along as
        display-only ``leave_code`` / ``leave_name`` keys (e.g. ``"SL"`` /
        ``"Sick Leave (USL)"``), read live from ``hr.leave.type`` — a type
        added in Time Off → Configuration → Time Off Types appears on the
        dashboard automatically, with no code change.  Types without a
        short code keep the generic ``Lv`` label (the front-end falls
        back) but still carry their name for the tooltip.
        """
        leave_type = leave.holiday_status_id
        return {
            "status": "leave",
            "hours": 0,
            "overtime": 0,
            "leave_code": (leave_type.code or "").strip(),
            "leave_name": leave_type.name or "",
        }

    @api.model
    def _cell_detail_leave_row(self, eid, d):
        """One synthetic detail row when *d* is a validated Time Off day.

        Rendered by the same popover template as punches (``punch_type =
        "leave"`` → LEAVE badge); the notes carry the Time Off Type name
        and the approved span, so clicking a ``Lv``/``SL`` cell answers
        "which leave is this?".  Matching follows the same validated-leave
        rule the matrix cells use.
        """
        if "hr.leave" not in self.env:
            return []
        leaves = self.env["hr.leave"].sudo().search([
            ("employee_id", "=", eid),
            ("state", "=", "validate"),
            ("date_from", "<", d + timedelta(days=1)),
            ("date_to", ">=", d),
        ])
        for leave in leaves:
            # Leave bounds in the employee's LOCAL calendar: hr.leave stores
            # naive-UTC datetimes, and a local-midnight leave start sits at
            # 18:00 UTC the previous day in Asia/Dhaka — the raw UTC date
            # would render the leave one day early.
            ls = self._punch_local(leave.date_from, leave.employee_id).date()
            le = self._punch_local(leave.date_to, leave.employee_id).date()
            if ls <= d.date() <= le:
                name = leave.holiday_status_id.name or "Time Off"
                span = str(ls)
                if le > ls:
                    span = "%s → %s" % (ls, le)
                return [{
                    "transaction_id": "leave-%s" % leave.id,
                    "device_id": "",
                    "device_name": "Time Off",
                    "punch_type": "leave",
                    "verification_type": "",
                    "sync_status": "",
                    "timestamp": "",
                    "time": "",
                    "time_display": "",
                    "date": str(d.date()),
                    "notes": "%s (%s)" % (name, span),
                    "store": "hr_leave",
                }]
        return []

    @api.model
    def _get_public_holiday_dates(self, employees, date_from, date_to):
        """Map employee id → set of local dates covered by a Public Holiday.

        A Public Holiday is a *global* ``resource.calendar.leaves`` row
        (``resource_id`` not set) — exactly what Time Off → Management →
        Public Holidays creates.  Core Odoo applies such a leave to a
        resource when the leave's calendar is unset (every schedule) or
        equal to the resource's calendar (``_leave_intervals_batch``,
        ``addons/resource/models/resource_calendar.py``), so the same
        rule decides applicability here — nothing is hardcoded and new,
        edited or removed holidays are picked up dynamically.

        Dates are resolved in each employee's calendar timezone, the
        same timezone the calculation engine schedules in.
        """
        result = {emp.id: set() for emp in employees}
        if not employees:
            return result
        leaves = self.env["resource.calendar.leaves"].sudo().search([
            ("time_type", "=", "leave"),
            ("resource_id", "=", False),
            ("date_from", "<",
             fields.Datetime.to_string(date_to + timedelta(days=1))),
            ("date_to", ">=", fields.Datetime.to_string(date_from)),
        ])
        if not leaves:
            return result
        engine = self._get_engine()
        calendars = {emp.id: engine._get_calendar(emp) for emp in employees}
        # Local-date spans per (leave, timezone) — usually one company tz.
        spans = {}
        for leave in leaves:
            for emp in employees:
                # A Public Holiday applies to EVERY employee of the company
                # it was created for — "Time Off → Management → Public
                # Holidays" is a company-scoped wizard.  Fallbacks for rows
                # without a company: a calendar-less leave applies to every
                # schedule; a calendar-stamped leave applies when it matches
                # the employee's effective (company) calendar OR the
                # employee's own working calendar (core Odoo stamps those
                # with the employee calendar, e.g. "Unisoft Working Times",
                # while the engine resolves the company default first).
                if leave.company_id:
                    if emp.company_id.id != leave.company_id.id:
                        continue
                elif leave.calendar_id:
                    own_cal = emp.resource_calendar_id
                    applicable = {
                        c.id for c in (calendars[emp.id], own_cal) if c
                    }
                    if leave.calendar_id.id not in applicable:
                        continue
                tz_name = str(engine._resolve_timezone(emp))
                key = (leave.id, tz_name)
                if key not in spans:
                    start = engine._utc_to_local(leave.date_from, emp).date()
                    end = engine._utc_to_local(leave.date_to, emp).date()
                    spans[key] = (start, end)
                d, end = spans[key]
                while d <= end:
                    result[emp.id].add(d)
                    d += timedelta(days=1)
        return result

    @api.model
    def _utc_to_local(self, utc_dt, employee=None):
        """Convert a naive UTC datetime to a timezone-aware datetime."""
        return self._get_engine()._utc_to_local(utc_dt, employee)

    @api.model
    def _company_timezone(self):
        """Return the pytz timezone for the company's attendance clock.

        Resolution order mirrors the calculation engine's company-first policy:
        the company's ``attendance_timezone`` config, then its resource
        calendar's timezone, then UTC.  Never the server's local timezone.
        """
        company = self.env.company
        tz_name = (
            company.attendance_timezone
            or (company.resource_calendar_id.tz
                if company.resource_calendar_id else None)
            or "UTC"
        )
        try:
            return pytz_timezone(tz_name)
        except Exception:
            _logger.warning("Unrecognised company timezone %r — falling back to UTC", tz_name)
            return pytz_utc

    @api.model
    def _punch_local(self, utc_dt, employee=None):
        """Convert a naive-UTC punch datetime to company/employee-local time.

        Returns a timezone-aware datetime (or ``None`` when *utc_dt* is falsy).
        When an employee is supplied the engine's calendar-based timezone is
        used (company calendar first); otherwise the company attendance
        timezone is used.  This is presentation-only — stored values stay
        naive UTC.
        """
        if not utc_dt:
            return None
        if employee:
            tz = self._get_engine()._resolve_timezone(employee)
        else:
            tz = self._company_timezone()
        try:
            return pytz_utc.localize(utc_dt).astimezone(tz)
        except Exception:
            return utc_dt

    @api.model
    def _utc_iso(self, utc_dt):
        """Format a naive-UTC datetime as ISO-8601 with an explicit UTC offset.

        ``2026-08-17 04:01:13`` → ``2026-08-17T04:01:13+00:00`` so the JS
        ``new Date(...)`` parser treats it as an absolute instant (a naive
        ``"YYYY-MM-DD HH:MM:SS"`` string is parsed as *local* browser time).
        """
        if not utc_dt:
            return ""
        try:
            return pytz_utc.localize(utc_dt).isoformat()
        except Exception:
            return str(utc_dt)

    @api.model
    def _punch_time_strings(self, utc_dt, employee=None):
        """Return ``(timestamp_iso, time, time_display, local_date)`` for one punch.

        ``timestamp_iso`` is an absolute-UTC ISO-8601 string for JS relative
        time; ``time`` and ``time_display`` are the company/employee-local
        wall-clock strings (``HH:MM:SS`` and ``H:MM AM/PM``); ``local_date``
        is the company/employee-local calendar date of the punch.
        """
        if not utc_dt:
            return "", "", "", ""
        local_dt = self._punch_local(utc_dt, employee)
        time_s = local_dt.strftime("%H:%M:%S") if local_dt else ""
        local_date = str(local_dt.date()) if local_dt else ""
        return self._utc_iso(utc_dt), time_s, self._format_time_12h(time_s), local_date

    @api.model
    def _local_day_utc_window(self, local_date):
        """Return ``(start_utc, end_utc)`` naive UTC spanning company-local day.

        The timezone-safe query window for one company-local calendar day —
        never a naive ``punch_time::date = local_date``.  Mirrors the
        finalization service's ``_day_utc_window``.
        """
        tz = self._company_timezone()
        start_local = tz.localize(datetime.combine(local_date, datetime.min.time()))
        end_local = tz.localize(
            datetime.combine(local_date + timedelta(days=1), datetime.min.time()))
        return (
            start_local.astimezone(pytz_utc).replace(tzinfo=None),
            end_local.astimezone(pytz_utc).replace(tzinfo=None),
        )

    # ══════════════════════════════════════════════════════════════════════
    # Public entry point
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def get_dashboard_data(self, period="today", department_id=None,
                           employee_id=None, month=None, year=None,
                           role=None, designation=None, status=None,
                           punch_type=None, device_id=None,
                           job_position_id=None, job_title=None,
                           self_service=None):
        """
        Return dashboard data in a single RPC call.

        The database is the primary source of truth.  The Mock ZKTeco API
        is used as a fallback ONLY when there is no local attendance data
        (i.e. the sync hasn't run yet or the system is in testing mode).

        ``self_service=True`` marks a "My Attendance" request: the viewer
        is scoped to their OWN employee even when they hold HR attendance
        groups, and any client-supplied ``employee_id`` is ignored.
        """
        self._ensure_attendance_access()
        # ── Access control: non-HR users are scoped to their own record ──
        is_self_service, employee_id = self._resolve_viewer(
            employee_id, self_service=self_service,
        )
        if is_self_service:
            # A regular employee sees only their own live attendance — never
            # the mock/testing API and never aggregate/other-employee data.
            department_id = None
            role = designation = status = punch_type = device_id = None
            job_position_id = job_title = None
            current_employee = self._viewer_employee_info()
            if not employee_id:
                return self._empty_self_service_payload(
                    period, month, year, current_employee=current_employee,
                )
            result = self._get_dashboard_from_db(
                period, department_id, employee_id, month, year,
                role=None, designation=None, status=None,
                self_service=True,
            )
            # Strip HR-only extras so no aggregate data leaks into self-service.
            f = result.get("filters") or {}
            result["filters"] = {
                "months": f.get("months", []),
                "years": f.get("years", []),
                "current_month": f.get("current_month", month),
                "current_year": f.get("current_year", year),
                "current_period": f.get("current_period", period),
            }
            result["department_summary"] = []
            result["recent_records"] = []
            result["current_employee"] = current_employee
            return result

        # ── DB first — the database handles every filter natively (org,
        # month/year, status, punch type, device).  The API stays a pure
        # fallback for systems with no local attendance data yet. ────────
        db_result = None
        try:
            db_result = self._get_dashboard_from_db(
                period, department_id, employee_id, month, year,
                role=role, designation=designation, status=status,
                punch_type=punch_type, device_id=device_id,
                job_position_id=job_position_id, job_title=job_title,
            )
        except Exception:
            _logger.exception("DB dashboard failed — falling back to API")

        # DB-computed filters must never fall back to the unfiltered API —
        # that would silently drop the filter the user asked for.
        force_db = any([status, punch_type, device_id,
                        job_position_id, job_title])
        has_local_data = bool(
            (db_result or {}).get("kpi", {}).get("total_hours_today", 0) > 0)
        if db_result is not None and (has_local_data or force_db):
            # Enrich with API-sourced department_summary + recent activity
            client = self.env["zkteco.api.client"]
            if client.is_configured:
                dash = client.fetch_dashboard()
                if dash:
                    db_result["department_summary"] = dash.get("department_summary", [])
                    db_result["recent_records"] = dash.get("recent_records", [])[:50]
            return db_result

        # ── API fallback (only when there is no local data and no
        # DB-computed filter is active) ────────────────────────────────
        client = self.env["zkteco.api.client"]
        if client.is_configured:
            try:
                return self._get_dashboard_from_api(
                    client, period, department_id, employee_id, month, year,
                    role=role, designation=designation, status=status,
                    punch_type=punch_type, device_id=device_id,
                )
            except Exception:
                _logger.exception("API dashboard failed — returning DB result")

        return db_result or self._get_dashboard_from_db(
            period, department_id, employee_id, month, year,
            role=role, designation=designation, status=status,
            punch_type=punch_type, device_id=device_id,
            job_position_id=job_position_id, job_title=job_title,
        )

    # ══════════════════════════════════════════════════════════════════════
    # API data path
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _get_dashboard_from_api(self, client, period, department_id,
                                employee_id, month, year,
                                role=None, designation=None, status=None,
                                punch_type=None, device_id=None):
        today = date.today()
        month = int(month) if month else today.month
        year = int(year) if year else today.year

        period_start, period_end = self._get_date_range(period, today, month, year)
        matrix_start = period_start
        matrix_end = period_end

        # ── Resolve department filter ──────────────────────────────────
        dept_name = None
        if department_id:
            try:
                dept = self.env["hr.department"].sudo().browse(int(department_id))
                dept_name = dept.name if dept.exists() else None
            except (ValueError, TypeError):
                dept_name = str(department_id)

        # ── Fetch data from API (parallel-safe — independent calls) ────
        api_att = client.fetch_attendance(
            matrix_start, matrix_end,
            department=dept_name,
            employee_id=int(employee_id) if employee_id else None,
            role=role,
            designation=designation,
            status=status,
            punch_type=punch_type,
            device_id=device_id,
        )
        api_emp = client.fetch_employees()
        api_filters = client.fetch_filters()
        api_dash = client.fetch_dashboard()

        records = api_att.get("records", []) if api_att else []
        all_employees = api_emp.get("employees", []) if api_emp else []

        # Filter employees client-side to match the API filters
        employees = all_employees
        if dept_name:
            employees = [e for e in employees if e.get("department") == dept_name]
        if employee_id:
            eid = int(employee_id)
            employees = [e for e in employees if e.get("employee_id") == eid]
        if role:
            employees = [e for e in employees if e.get("role") == role]
        if designation:
            employees = [e for e in employees if e.get("designation") == designation]

        # ── KPI Cards (period-aware, same as DB path) ──────────────────
        period_str = str(period_start)
        period_end_str = str(period_end)
        period_records = [
            r for r in records
            if r.get("date", "") >= period_str and r.get("date", "") <= period_end_str
        ]

        kpi = self._compute_kpi_from_api(period_records, employees)

        # ── Attendance Matrix ──────────────────────────────────────────
        matrix_dates = [
            matrix_start + timedelta(days=i)
            for i in range((matrix_end - matrix_start).days + 1)
        ]
        matrix = self._build_matrix_from_api(
            employees, records, matrix_dates, today, matrix_start,
            has_filter=any([role, designation, status, punch_type, device_id]),
        )

        # ── Filter options ─────────────────────────────────────────────
        api_depts = api_filters.get("departments", []) if api_filters else []
        api_roles = api_filters.get("roles", []) if api_filters else []
        api_desigs = api_filters.get("designations", []) if api_filters else []
        api_statuses = api_filters.get("statuses", []) if api_filters else []
        api_punch_types = api_filters.get("punch_types", []) if api_filters else []
        api_devices = api_filters.get("devices", []) if api_filters else []
        filters = {
            "departments": [{"id": d, "name": d} for d in api_depts],
            "employees": [
                {"id": e["employee_id"], "name": e["employee_name"]}
                for e in all_employees
            ],
            "roles": [{"id": r, "name": r} for r in api_roles],
            "designations": [{"id": d, "name": d} for d in api_desigs],
            "statuses": [{"id": s, "name": s} for s in api_statuses],
            "punch_types": [{"id": p, "name": p} for p in api_punch_types],
            "devices": [{"id": d, "name": d} for d in api_devices],
            "months": [
                {"value": m, "label": date(year, m, 1).strftime("%B")}
                for m in range(1, 13)
            ],
            "years": [
                {"value": y, "label": str(y)}
                for y in range(today.year - 2, today.year + 1)
            ],
            "current_month": month,
            "current_year": year,
            "current_period": period,
        }

        # ── Enrich with dashboard extras ───────────────────────────────
        dept_summary = api_dash.get("department_summary", []) if api_dash else []
        recent = api_dash.get("recent_records", []) if api_dash else []

        return {
            "kpi": kpi,
            "matrix": matrix,
            "filters": filters,
            "department_summary": dept_summary,
            "recent_records": recent[:50],
        }

    @api.model
    def _compute_kpi_from_api(self, today_records, employees):
        """Build the KPI dict from a single day's attendance records."""
        total_emp = len(employees)

        if not today_records:
            return {
                "total_employees": total_emp,
                "present_today": 0,
                "absent_today": total_emp,
                "late_today": 0,
                "on_leave_today": 0,
                "total_hours_today": 0.0,
                "avg_hours_today": 0.0,
                "attendance_rate": 0,
            }

        # Group records by employee
        emp_records: dict[int, list[dict]] = {}
        for r in today_records:
            eid = r.get("employee_id")
            if eid is not None:
                emp_records.setdefault(eid, []).append(r)

        present = 0
        absent = 0
        late = 0
        on_leave = 0
        total_hours = 0.0

        for eid, recs in emp_records.items():
            statuses = {r.get("status", "") for r in recs}
            if "on_leave" in statuses:
                on_leave += 1
            elif "absent" in statuses and len(statuses) == 1:
                absent += 1
            else:
                present += 1
                if "late" in statuses:
                    late += 1
                total_hours += self.env["zkteco.api.client"].compute_hours_from_records(recs)

        # Employees not in any records are absent
        recorded_ids = set(emp_records)
        absent += sum(1 for e in employees if e["employee_id"] not in recorded_ids)

        unique_with_hours = max(len(emp_records) - absent - on_leave, 1)

        return {
            "total_employees": total_emp,
            "present_today": present,
            "absent_today": absent,
            "late_today": late,
            "on_leave_today": on_leave,
            "total_hours_today": round(total_hours, 1),
            "avg_hours_today": round(total_hours / unique_with_hours, 1),
            "attendance_rate": round(present / max(total_emp, 1) * 100),
        }

    @api.model
    def _build_matrix_from_api(self, employees, records, matrix_dates,
                               today, matrix_start, has_filter=False):
        """Build the attendance matrix from API records."""
        # Index records by (employee_id, date)
        by_emp_date: dict[tuple, list[dict]] = {}
        for r in records:
            key = (r.get("employee_id"), r.get("date"))
            by_emp_date.setdefault(key, []).append(r)

        client = self.env["zkteco.api.client"]
        matrix_rows = []

        # Public Holidays apply to the API path exactly as to the DB path.
        holiday_dates = self._get_public_holiday_dates(
            self.env["hr.employee"].sudo().browse([
                e["employee_id"] for e in employees if e.get("employee_id")
            ]),
            matrix_dates[0] if matrix_dates else today,
            matrix_dates[-1] if matrix_dates else today,
        ) if matrix_dates else {}

        for emp in employees:
            eid = emp["employee_id"]
            daily_status = {}
            total_worked = 0.0
            present_days = 0
            absent_days = 0
            leave_days = 0
            holiday_days = 0

            for d in matrix_dates:
                day_key = str(d)
                if d > today:
                    daily_status[d.day] = {"status": "future", "hours": 0, "overtime": 0}
                    continue
                # Determine non-working days from the employee's calendar.
                odoo_emp = self.env["hr.employee"].sudo().browse(eid)
                is_weekend = d.weekday() in (4, 5)
                if odoo_emp.exists():
                    is_weekend = self._is_non_working_day(odoo_emp, d)
                if is_weekend:
                    daily_status[d.day] = {"status": "weekend", "hours": 0, "overtime": 0}
                    continue
                if d in holiday_dates.get(eid, ()):
                    daily_status[d.day] = {"status": "holiday", "hours": 0, "overtime": 0}
                    holiday_days += 1
                    continue

                day_recs = by_emp_date.get((eid, day_key), [])
                if day_recs:
                    statuses = {r.get("status", "") for r in day_recs}
                    if "on_leave" in statuses:
                        st = "leave"
                        leave_days += 1
                    elif "late" in statuses:
                        st = "late"
                        present_days += 1
                    elif "half_day" in statuses:
                        st = "half_day"
                        present_days += 1
                    elif "early_out" in statuses:
                        st = "early_out"
                        present_days += 1
                    elif "absent" in statuses and len(statuses) == 1:
                        st = "absent"
                        absent_days += 1
                    else:
                        st = "present"
                        present_days += 1

                    hours = client.compute_hours_from_records(day_recs)
                    # Overtime = time worked beyond 18:30 (latest checkout)
                    _ot_cutoff = 18 * 60 + 30
                    overtime = 0.0
                    for r in day_recs:
                        if r.get("punch_type") == "check_out":
                            ts = r.get("timestamp") or ""
                            try:
                                co_dt = datetime.fromisoformat(ts)
                                co_m = co_dt.hour * 60 + co_dt.minute + co_dt.second / 60.0
                                if co_m > _ot_cutoff:
                                    ot = (co_m - _ot_cutoff) / 60.0
                                    if ot > overtime:
                                        overtime = ot
                            except (ValueError, TypeError):
                                pass
                    daily_status[d.day] = {"status": st, "hours": hours, "overtime": round(overtime, 1)}
                    total_worked += hours
                else:
                    if has_filter:
                        daily_status[d.day] = {"status": "", "hours": 0, "overtime": 0}
                    else:
                        daily_status[d.day] = {"status": "absent", "hours": 0, "overtime": 0}
                        absent_days += 1

            matrix_rows.append({
                "id": eid,
                "name": emp.get("employee_name", ""),
                "designation": emp.get("designation", ""),
                "department": emp.get("department", ""),
                "avatar_url": f"/web/image/hr.employee/{eid}/avatar_128",
                "daily_status": daily_status,
                "worked_hours": round(total_worked, 1),
                "present_days": present_days,
                "absent_days": absent_days,
                "leave_days": leave_days,
                "holiday_days": holiday_days,
            })

        return {
            "dates": [
                {"day": d.day, "weekday": d.strftime("%a"), "date": str(d)}
                for d in matrix_dates
            ],
            "employees": matrix_rows,
            "month_label": matrix_start.strftime("%B %Y"),
        }

    # ══════════════════════════════════════════════════════════════════════
    # DB data path — the primary source when the mock API is not configured
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _employee_org_domain(self, department_id=None, job_position_id=None,
                             job_title=None, employee_id=None):
        """Search domain for the dashboard's employee pool.

        Organisational filters are applied server-side in ONE indexed
        query — the front-end never filters employees itself.  Every
        argument is optional; the base domain keeps the allowed-companies
        scope, which is the multi-company equivalent of the record rules
        for the sudo() read the dashboard performs.
        """
        domain = [
            ("active", "=", True),
            ("company_id", "in", self.env.companies.ids),
        ]
        if department_id:
            domain.append(("department_id", "=", int(department_id)))
        if job_position_id:
            domain.append(("job_id", "=", int(job_position_id)))
        if job_title:
            domain.append(("job_title", "=", str(job_title)))
        if employee_id:
            domain.append(("id", "=", int(employee_id)))
        return domain

    @api.model
    def _get_status_filter_options(self):
        """Every status the DB dashboard can filter on — nothing invented.

        The five attendance-level values are the canonical engine statuses
        (``attendance.calculation.engine._derive_status``); ``absent``,
        ``leave`` and ``holiday`` are the day-level statuses the matrix
        itself derives (``holiday`` = a Public Holiday configured in
        Time Off → Management → Public Holidays, i.e. a global
        ``resource.calendar.leaves`` row).
        Technical values are preserved — the labels are display-only.

        ``half_day`` is no longer offered: the classification was removed and
        new records can never carry it.  Historical rows that still store it
        keep rendering as Half Day in the matrix (the cell mapping honours
        stored values); they are simply no longer a filter choice.
        """
        return [
            {"id": "present", "name": "Present"},
            {"id": "late", "name": "Late"},
            {"id": "early_out", "name": "Early Out"},
            {"id": "late_early", "name": "Late / Early"},
            {"id": "missing_checkout", "name": "Missing Checkout"},
            {"id": "absent", "name": "Absent"},
            {"id": "leave", "name": "On Leave"},
            {"id": "holiday", "name": "Holiday"},
        ]

    @api.model
    def _get_device_filter_options(self):
        """Devices that actually exist — never hardcoded.

        Source of truth is the database: every distinct device serial in
        ``attendance.device.log`` (the exact field device filtering queries
        on) unioned with the configured ``usl.zkteco.config`` devices.  A
        device that starts producing punches appears here automatically,
        with no code change.

        Cached per process for ``_DEVICE_FILTER_TTL_SECONDS`` — this list
        is display-only dropdown data; punches are ingested and filtered
        (server-side, on ``attendance.device_log``) independently of it.
        """
        key = self.env.cr.dbname
        now = time.monotonic()
        # Tests assert that a device created mid-test appears in the very
        # next render's options — bypass the TTL under --test-enable.
        if not (config.get("test_enable") or config.get("test_file")):
            with _DEVICE_FILTER_CACHE_LOCK:
                cached = _DEVICE_FILTER_CACHE.get(key)
                if cached and now - cached[0] < _DEVICE_FILTER_TTL_SECONDS:
                    return list(cached[1])  # shallow copy; dicts never mutated
        options, cacheable = self._compute_device_filter_options()
        if cacheable:
            with _DEVICE_FILTER_CACHE_LOCK:
                _DEVICE_FILTER_CACHE[key] = (time.monotonic(), options)
            return list(options)
        return options

    @api.model
    def _compute_device_filter_options(self):
        """Uncached body of :meth:`_get_device_filter_options`.

        Returns ``(options, cacheable)``; ``cacheable`` is False only when
        the device-log aggregation failed, so transient DB errors recompute
        on the next call instead of pinning an empty list for a TTL.
        """
        options = []
        seen = set()
        cacheable = True
        if "usl.zkteco.config" in self.env:
            for dev in self.env["usl.zkteco.config"].sudo().search(
                    [("active", "=", True)]):
                if dev.name and dev.name not in seen:
                    seen.add(dev.name)
                    options.append({"id": dev.name, "name": dev.name})
        if "attendance.device.log" in self.env:
            Log = self.env["attendance.device.log"].sudo()
            try:
                rows = Log._read_group(
                    [], ["device_id"], ["device_name:array_agg"],
                )
            except Exception:
                rows = []
                cacheable = False
            for device_serial, names in rows:
                if not device_serial or device_serial in seen:
                    continue
                seen.add(device_serial)
                label = next((n for n in (names or []) if n), None)
                name = (
                    f"{label} ({device_serial})"
                    if label and label != device_serial
                    else (label or device_serial)
                )
                options.append({"id": device_serial, "name": name})
        options.sort(key=lambda o: o["name"])
        return options, cacheable

    @api.model
    def _get_dashboard_from_db(self, period, department_id, employee_id,
                               month, year, role=None, designation=None,
                               status=None, punch_type=None, device_id=None,
                               job_position_id=None, job_title=None,
                               self_service=False):
        today = date.today()
        filter_status = status  # save before local variable shadows it
        month = int(month) if month else today.month
        year = int(year) if year else today.year
        if department_id:
            try:
                department_id = int(department_id)
            except (ValueError, TypeError):
                # API-provided string name — resolve back to Odoo ID
                dept = self.env["hr.department"].sudo().search(
                    [("name", "=", department_id)], limit=1
                )
                department_id = dept.id if dept else None
        if employee_id:
            try:
                employee_id = int(employee_id)
            except (ValueError, TypeError):
                employee_id = None
        if job_position_id:
            try:
                job_position_id = int(job_position_id)
            except (ValueError, TypeError):
                job_position_id = None
        if job_title:
            job_title = str(job_title) or None

        # ── Per-process result cache (token-driven — see _TTLCache) ────
        # The key captures every input the compute below reads (role and
        # designation are currently unread in the DB path but stay keyed,
        # future-proof; ``today`` keys the day rollover).  The token is
        # read BEFORE the DB reads: an entry computed while a punch
        # commits mid-flight keeps the older token and dies on the next
        # call.
        cache_key = cache_token = None
        if self._dashboard_cache_enabled():
            cache_key = (
                self.env.cr.dbname, "dash_v1", bool(self_service),
                employee_id, str(period), department_id, job_position_id,
                job_title, month, year, role, designation, status,
                punch_type, str(device_id) if device_id else None,
                tuple(sorted(self.env.companies.ids)), today,
            )
            cache_token = self.env["attendance.redis.service"]\
                .get_last_update_timestamp()
            cached = _dashboard_payload_cache.get(cache_key, cache_token)
            if cached is not None:
                # Shallow copy: callers only ever assign top-level keys on
                # the returned dict; nested values are treated read-only.
                return dict(cached)

        period_start, period_end = self._get_date_range(period, today, month, year)

        matrix_start = period_start
        matrix_end = period_end
        matrix_dates = [
            matrix_start + timedelta(days=i)
            for i in range((matrix_end - matrix_start).days + 1)
        ]

        # ── Employee pool — all organisational filters server-side ─────
        Employee = self.env["hr.employee"].sudo()
        if self_service and employee_id:
            # Self-service: ``employee_id`` was resolved SERVER-SIDE from the
            # logged-in user (see ``_resolve_viewer``).  The viewer's own row
            # must ALWAYS be in the matrix — the generic active/company pool
            # below must never hide it (archived employee, or an employee
            # whose company is outside the user's allowed companies).
            all_employees = Employee.browse(
                employee_id
            ).exists()
            pool = Employee.browse()
        else:
            # One base search feeds BOTH the matrix pool and the cascading
            # filter pools built further below — the per-filter variants
            # are .filtered() derivations over this recordset.  NOTE: the
            # lambdas rely on the filter locals being normalized to
            # int/str/None by the argument handling at the top of this
            # method (department_id/job_position_id/employee_id ints,
            # job_title str) — keep that code above this point.
            pool = Employee.search(
                self._employee_org_domain(),
                order="name",
            )
            all_employees = pool.filtered(lambda e: (
                (not department_id or e.department_id.id == department_id)
                and (not job_position_id or e.job_id.id == job_position_id)
                and (not job_title or e.job_title == job_title)
                and (not employee_id or e.id == employee_id)))

        # Widen the UTC search window by one day on each side: with
        # local-calendar day bucketing (below), a record whose local day is
        # inside the matrix range can have a UTC check_in one day outside it
        # (00:00-06:00 local punches in a UTC+ zone).
        matrix_att = self.env["hr.attendance"].sudo().search([
            ("check_in", ">=", fields.Datetime.to_string(matrix_start - timedelta(days=1))),
            ("check_in", "<", fields.Datetime.to_string(matrix_end + timedelta(days=2))),
        ])

        matrix_leaves = self.env["hr.leave"].sudo().search([
            ("state", "=", "validate"),
            ("date_from", "<", fields.Datetime.to_string(matrix_end + timedelta(days=1))),
            ("date_to", ">=", fields.Datetime.to_string(matrix_start)),
        ]) if "hr.leave" in self.env else self.env["hr.attendance"].browse()

        # ── Public Holidays (Time Off → Management → Public Holidays) ────
        # Global resource.calendar.leaves rows applicable to each
        # employee's effective calendar, as local dates.
        holiday_dates = self._get_public_holiday_dates(
            all_employees, matrix_start, matrix_end)

        # ── Punch/device day-matching sets ─────────────────────────────
        # Day-level punch filters (Face / Fingerprint / Device) resolve to
        # "the employee has at least one matching raw punch that day" in
        # ``attendance.device.log``.  Days are bucketed by the COMPANY-LOCAL
        # calendar date of the punch — the same bucketing the matrix now
        # uses for ``check_in`` — so cells and punches always agree.  (UTC
        # bucketing put every punch between local midnight and the UTC
        # offset boundary — 00:00-06:00 in Asia/Dhaka — onto the previous
        # day's cell.)
        has_log_model = "attendance.device.log" in self.env
        range_punch_domain = [
            ("employee_id", "in", all_employees.ids),
            ("punch_time", ">=", fields.Datetime.to_string(matrix_start - timedelta(days=1))),
            ("punch_time", "<", fields.Datetime.to_string(matrix_end + timedelta(days=2))),
        ]
        verification_days = None   # emp id → {date} with a face/fingerprint punch
        device_days = None         # emp id → {date} with a punch from device_id
        device_punch_times = None  # (emp id, date) → [punch datetimes] — "manual" rule
        if has_log_model and all_employees:
            if punch_type in ("face", "fingerprint"):
                logs = self.env["attendance.device.log"].sudo().search(
                    range_punch_domain
                    + [("verification_type", "=", punch_type)])
                verification_days = {}
                for log in logs:
                    verification_days.setdefault(
                        log.employee_id.id, set(),
                    ).add(self._punch_local(log.punch_time, log.employee_id).date())
            if device_id:
                logs = self.env["attendance.device.log"].sudo().search(
                    range_punch_domain
                    + [("device_id", "=", str(device_id))])
                device_days = {}
                for log in logs:
                    device_days.setdefault(
                        log.employee_id.id, set(),
                    ).add(self._punch_local(log.punch_time, log.employee_id).date())
            if punch_type == "manual":
                # "Manual" days are settled check-in/out times with NO device
                # punch behind them (within the same tolerance the day-detail
                # popup uses) — approved Manual Attendance Requests and plain
                # manual entries.
                logs = self.env["attendance.device.log"].sudo().search(
                    range_punch_domain)
                device_punch_times = {}
                for log in logs:
                    device_punch_times.setdefault(
                        (log.employee_id.id,
                         self._punch_local(log.punch_time, log.employee_id).date()), [],
                    ).append(log.punch_time)

        def _tolerance_covered(punches, dt):
            return any(
                abs((dt - p).total_seconds())
                <= self._DEVICE_MATCH_TOLERANCE_SECONDS
                for p in punches
            )

        has_day_filter = bool(filter_status or punch_type or device_id)

        # ── Attendance Matrix — ONE filtered dataset for cells AND KPIs ─
        # All per-day metrics come from the canonical engine via the
        # computed fields on hr.attendance.  No independent calculations.
        # A day that does not satisfy the active status / punch-type /
        # device filters is blanked and excluded from every aggregate, so
        # the summary cards and the matrix can never disagree.
        matrix_employees = []
        kpi_present_count = 0
        kpi_late_count = 0
        kpi_leave_count = 0
        kpi_holiday_count = 0
        kpi_total_hours = 0.0
        kpi_present_days = 0

        for emp in all_employees:
            emp_att = matrix_att.filtered(lambda a: a.employee_id.id == emp.id)
            emp_leaves = matrix_leaves.filtered(lambda l: l.employee_id.id == emp.id)

            daily_status = {}
            total_worked = 0.0
            present_days = 0
            absent_days = 0
            leave_days = 0
            holiday_days = 0
            emp_has_late = False
            emp_has_leave = False

            for d in matrix_dates:
                if d > today:
                    daily_status[d.day] = {"status": "future", "hours": 0, "overtime": 0}
                    continue
                if self._is_non_working_day(emp, d):
                    daily_status[d.day] = {"status": "weekend", "hours": 0, "overtime": 0}
                    continue

                day_leave = None
                for leave in emp_leaves:
                    # Local-calendar leave bounds (same rule as the popup):
                    # naive-UTC leave datetimes must map to the employee's
                    # local day, not the raw UTC date.
                    ls = self._punch_local(leave.date_from, leave.employee_id).date()
                    le = self._punch_local(leave.date_to, leave.employee_id).date()
                    if ls <= d <= le:
                        day_leave = leave
                        break
                on_leave = day_leave is not None

                # Match attendance to the day column by the check-in's
                # COMPANY-LOCAL calendar date — the same local-day rule the
                # detail popup and the finalization engine use.  Bucketing
                # by the raw UTC check_in put every check-in between local
                # midnight and the UTC offset boundary (00:00-06:00 in
                # Asia/Dhaka) onto the PREVIOUS day's column, so night and
                # early-morning workers rendered as absent on the day they
                # actually worked.
                day_atts = emp_att.filtered(
                    lambda a: a.check_in
                    and self._punch_local(a.check_in, emp).date() == d
                )

                # ── Cell precedence ──────────────────────────────────────
                # 1. public holiday                → H for EVERY employee of
                #    the company the holiday was set for — a Public Holiday
                #    is a company-wide day off, whether or not the employee
                #    punched that day (worked hours remain visible in the
                #    day-detail popup).  Core Odoo subtracts public
                #    holidays from leave durations too, so a holiday never
                #    displays as leave either (hr_holidays hr_leave.py).
                # 2. validated leave + attendance  → leave (existing pair)
                # 3. attendance                    → engine status
                # 4. validated leave               → leave
                # 5. anything else                 → absent
                is_holiday = d in holiday_dates.get(emp.id, ())
                if is_holiday:
                    cell = {"status": "holiday", "hours": 0, "overtime": 0}
                elif on_leave and day_atts:
                    cell = self._leave_day_cell(day_leave)
                elif day_atts:
                    # Engine-computed fields — one record per day with
                    # the day-based attendance engine.  Open records are
                    # re-derived live so MC only appears past the
                    # scheduled end + buffer.
                    att = day_atts[0]
                    cell = {
                        "status": self._live_attendance_status(att),
                        "hours": round(att.worked_hours or 0.0, 1),
                        "overtime": round((att.overtime_minutes or 0) / 60.0, 1),
                    }
                elif on_leave:
                    cell = self._leave_day_cell(day_leave)
                else:
                    cell = {"status": "absent", "hours": 0, "overtime": 0}

                # ── Day-level filters — status AND punch type AND device ──
                if has_day_filter:
                    qualifies = True
                    if filter_status:
                        qualifies = cell["status"] == filter_status
                    if qualifies and verification_days is not None:
                        qualifies = d in verification_days.get(emp.id, ())
                    if qualifies and device_days is not None:
                        qualifies = d in device_days.get(emp.id, ())
                    if qualifies and device_punch_times is not None:
                        punches = device_punch_times.get((emp.id, d), [])
                        qualifies = bool(day_atts) and any(
                            (a.check_in
                             and not _tolerance_covered(punches, a.check_in))
                            or (a.check_out
                                and not _tolerance_covered(punches, a.check_out))
                            for a in day_atts
                        )
                    if not qualifies:
                        # Non-matching days render blank (the convention the
                        # status filter already used).  Weekend and future
                        # cells are never blanked — handled above.
                        daily_status[d.day] = {"status": "", "hours": 0}
                        continue

                daily_status[d.day] = cell
                if cell["status"] == "leave":
                    leave_days += 1
                    emp_has_leave = True
                elif cell["status"] == "holiday":
                    # Non-working paid-style day: never absent, no hours.
                    holiday_days += 1
                elif cell["status"] == "absent":
                    absent_days += 1
                else:
                    present_days += 1
                    total_worked += cell["hours"]
                    if cell["status"] in ("late", "late_early"):
                        emp_has_late = True

            if present_days:
                kpi_present_count += 1
            if emp_has_late:
                kpi_late_count += 1
            if emp_has_leave:
                kpi_leave_count += 1
            if holiday_days:
                kpi_holiday_count += 1
            kpi_total_hours += total_worked
            kpi_present_days += present_days

            matrix_employees.append({
                "id": emp.id,
                "name": emp.name,
                "designation": emp.job_title or "",
                "department": emp.department_id.name or "",
                "avatar_url": f"/web/image/hr.employee/{emp.id}/avatar_128",
                "daily_status": daily_status,
                "worked_hours": round(total_worked, 1),
                "present_days": present_days,
                "absent_days": absent_days,
                "leave_days": leave_days,
                "holiday_days": holiday_days,
            })
        matrix = {
            "dates": [
                {"day": d.day, "weekday": d.strftime("%a"), "date": str(d)}
                for d in matrix_dates
            ],
            "employees": matrix_employees,
            "month_label": matrix_start.strftime("%B %Y"),
        }

        # ── KPI Cards — derived from the SAME filtered day data ─────────
        # (previously computed from an unfiltered hr.attendance search, so
        # the summary cards ignored every organisational / status / punch /
        # device filter the matrix applied)
        total_emp = len(all_employees)
        # "Absent" counts employees with at least one real absent day —
        # an employee whose non-working days are holidays or leaves is
        # NOT absent (the matrix's own absent_days already excludes them).
        absent_count = len(
            [e for e in matrix_employees if e["absent_days"] > 0])
        kpi = {
            "total_employees": total_emp,
            "present_today": kpi_present_count,
            "absent_today": absent_count,
            "late_today": kpi_late_count,
            "on_leave_today": kpi_leave_count,
            "holidays_today": kpi_holiday_count,
            "total_hours_today": round(kpi_total_hours, 1),
            "avg_hours_today": round(kpi_total_hours / max(kpi_present_days, 1), 1),
            "attendance_rate": round(kpi_present_count / total_emp * 100) if total_emp else 0,
        }

        # ── Filter options — real data, mutually narrowed (cascading) ───
        # Every option list is computed from the pool with the OTHER
        # organisational filters applied, so selecting a department narrows
        # the job-position / job-title / employee lists and vice versa.
        # Lists are never hardcoded: they come straight from the records.
        Employee = self.env["hr.employee"].sudo()
        if self_service:
            dept_pool = job_pool = title_pool = emp_pool = Employee.browse()
        else:
            # Cascading pools are Python derivations of the ONE base pool
            # searched above (each list applies every filter except its
            # own). The lambdas depend on the normalized filter locals —
            # see the note at the base search.
            dept_pool = pool.filtered(lambda e: (
                (not job_position_id or e.job_id.id == job_position_id)
                and (not job_title or e.job_title == job_title)
                and (not employee_id or e.id == employee_id)))
            job_pool = pool.filtered(lambda e: (
                (not department_id or e.department_id.id == department_id)
                and (not job_title or e.job_title == job_title)
                and (not employee_id or e.id == employee_id)))
            title_pool = pool.filtered(lambda e: (
                (not department_id or e.department_id.id == department_id)
                and (not job_position_id or e.job_id.id == job_position_id)
                and (not employee_id or e.id == employee_id)))
            emp_pool = pool.filtered(lambda e: (
                (not department_id or e.department_id.id == department_id)
                and (not job_position_id or e.job_id.id == job_position_id)
                and (not job_title or e.job_title == job_title)))

        filters = {
            "departments": [
                {"id": d.id, "name": d.name}
                for d in dept_pool.mapped("department_id").sorted("name")
            ],
            "job_positions": [
                {"id": j.id, "name": j.name}
                for j in job_pool.mapped("job_id").sorted("name")
            ],
            "job_titles": [
                {"id": t, "name": t}
                for t in sorted({t for t in title_pool.mapped("job_title") if t})
            ],
            "employees": [{"id": e.id, "name": e.name} for e in emp_pool],
            "statuses": self._get_status_filter_options(),
            "punch_types": [
                {"id": "face", "name": "Face"},
                {"id": "fingerprint", "name": "Fingerprint"},
                {"id": "manual", "name": "Manual"},
            ],
            "devices": self._get_device_filter_options(),
            "months": [
                {"value": m, "label": date(year, m, 1).strftime("%B")}
                for m in range(1, 13)
            ],
            "years": [
                {"value": y, "label": str(y)}
                for y in range(today.year - 2, today.year + 1)
            ],
            "current_month": month,
            "current_year": year,
            "current_period": period,
        }

        payload = {
            "kpi": kpi, "matrix": matrix, "filters": filters,
            "department_summary": [],
            "recent_records": [],
        }
        if cache_key is not None:
            _dashboard_payload_cache.set(cache_key, cache_token, payload)
            return dict(payload)
        return payload

    @api.model
    def _get_api_filter_list(self, key):
        """Return a {id, name} list for *key* from the API filters, or []."""
        client = self.env["zkteco.api.client"]
        if not client.is_configured:
            return []
        data = client.fetch_filters()
        if not data:
            return []
        return [{"id": v, "name": v} for v in data.get(key, [])]

    @api.model
    def _get_status_filter_list(self):
        """Return status filter options including DB-computed statuses."""
        base = self._get_api_filter_list("statuses")
        # Add DB-computed statuses that the API doesn't provide natively
        existing = {s["id"] for s in base}
        for extra in ("late_early", "missing_checkout"):
            if extra not in existing:
                base.append({"id": extra, "name": extra})
        return base

    @api.model
    def get_my_employee_id(self):
        """Return the employee ID of the current logged-in user, or 0."""
        self._ensure_attendance_access()
        user = self.env.user
        emp = user.employee_id
        if emp:
            return emp.id
        # Fallback: search by user's partner/name
        emp = self.env["hr.employee"].sudo().search([
            ("user_id", "=", user.id),
        ], limit=1)
        return emp.id if emp else 0

    # ══════════════════════════════════════════════════════════════════════
    # Access control — self-service scoping
    #
    # The "My Attendance" menu is exposed to every internal user
    # (``base.group_user``), but the dashboard model must never leak other
    # employees' attendance to a regular employee.  These helpers are the
    # server-side guarantee: a non-HR user is *always* scoped to their own
    # ``hr.employee`` record, no matter what ``employee_id`` they pass.
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _current_employee(self):
        """Resolve the ``hr.employee`` record for the current user (or empty).

        Resolution order (deterministic):
          1. ``user.employee_id`` — the company-dependent compute Odoo uses
             everywhere (picks the employee linked to the active company);
          2. first ``hr.employee`` whose ``user_id`` is this user, searched
             with an explicit ``id`` order so a user with several employee
             records always resolves to the SAME one (lowest id) instead
             of an arbitrary alphabetical pick.

        No employee records are ever created or modified here.
        """
        user = self.env.user
        emp = user.employee_id
        if emp:
            return emp
        emp = self.env["hr.employee"].sudo().search(
            [("user_id", "=", user.id)], limit=1, order="id",
        )
        return emp

    @api.model
    def _dashboard_cache_enabled(self):
        """False under --test-enable/--test-file: tests assert dynamic
        values across sequential calls, and TransactionCase never commits,
        so the postcommit Redis bump that invalidates real traffic never
        fires inside a test."""
        return not (config.get("test_enable") or config.get("test_file"))

    @api.model
    def _ensure_attendance_access(self):
        """Deny-tier guard for every public dashboard RPC.

        Members of ``usl_attendances.group_attendance_no_access`` must not
        read or mutate attendance through ANY dashboard endpoint, even
        though they are internal users (base.group_user) who would
        otherwise pass the model ACL.
        """
        if self.env.user.has_group("usl_attendances.group_attendance_no_access"):
            raise AccessError(
                self.env._(
                    "Your user has No Attendance Access. Please contact "
                    "your administrator if you need attendance access."
                )
            )

    @api.model
    def _is_hr_user(self):
        """True if the current user may view all employees' attendance.

        HR officers, HR managers, and administrators get the full dashboard.
        Everyone else is restricted to their own record (self-service).
        """
        user = self.env.user
        return (
            user.has_group("base.group_system")
            or user.has_group("hr_attendance.group_hr_attendance_officer")
            or user.has_group("hr_attendance.group_hr_attendance_manager")
        )

    @api.model
    def _resolve_viewer(self, employee_id, self_service=False):
        """Return ``(is_self_service, effective_employee_id)`` for a request.

        Non-HR users are forced into self-service scope regardless of the
        ``employee_id`` they supply — this is what stops a regular employee
        from reading another employee's attendance by tampering with the id.

        Self-service requests (the "My Attendance" menu) are ALSO scoped to
        the logged-in user's own employee — including for HR/attendance
        officers.  An officer's all-employees view belongs to the management
        "Attendances" dashboard, never to self-service.  The employee is
        always derived from ``env.user``; any client-supplied ``employee_id``
        is ignored in self-service mode.  A user with no linked employee
        resolves to ``0`` (controlled empty payload upstream).
        """
        if self_service or self.env.context.get("self_service"):
            emp = self._current_employee()
            return True, (emp.id if emp else 0)
        if self._is_hr_user():
            return False, employee_id
        emp = self._current_employee()
        return True, (emp.id if emp else 0)

    @api.model
    def _viewer_employee_info(self):
        """Return ``{"id", "name"}`` for the current user's employee (or None).

        Lets the front-end anchor the self-service view to an explicitly
        resolved employee instead of guessing from the first matrix row.
        """
        emp = self._current_employee()
        if not emp:
            return None
        return {"id": emp.id, "name": emp.name}

    @api.model
    def _empty_self_service_payload(self, period, month, year,
                                    current_employee=None):
        """Minimal, safe dashboard payload for a self-service user with no
        linked employee.  ``current_employee`` is ``None`` here by
        definition — the front-end uses it to render the explicit
        "no employee linked" empty state instead of a blank page."""
        today = date.today()
        month = int(month) if month else today.month
        year = int(year) if year else today.year
        return {
            "kpi": {
                "total_employees": 0, "present_today": 0, "absent_today": 0,
                "late_today": 0, "on_leave_today": 0,
                "total_hours_today": 0.0, "avg_hours_today": 0.0,
                "attendance_rate": 0,
            },
            "matrix": {"dates": [], "employees": [], "month_label": ""},
            "filters": {
                "months": [
                    {"value": m, "label": date(year, m, 1).strftime("%B")}
                    for m in range(1, 13)
                ],
                "years": [
                    {"value": y, "label": str(y)}
                    for y in range(today.year - 2, today.year + 1)
                ],
                "current_month": month, "current_year": year,
                "current_period": period,
            },
            "department_summary": [],
            "recent_records": [],
            "current_employee": current_employee,
        }

    # ══════════════════════════════════════════════════════════════════════
    # Shared helpers
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _format_time_12h(self, time_val):
        """Convert 24 h time to 12 h format with AM/PM suffix.

        ``17:47`` → ``5:47 PM``, ``09:00`` → ``9:00 AM``.
        Handles ISO timestamps, ``HH:MM:SS``, ``HH:MM``, and time objects.
        """
        if not time_val:
            return ""
        try:
            s = str(time_val).strip()
            # ISO timestamp → extract time portion
            if "T" in s:
                t = datetime.fromisoformat(s).time()
            elif " " in s and (":" in s):
                t = datetime.strptime(s.split(" ")[1], "%H:%M:%S").time()
            else:
                s = s.split(".")[0]
                t = datetime.strptime(s, "%H:%M:%S").time() if s.count(":") >= 2 else \
                    datetime.strptime(s, "%H:%M").time()
            hour = t.hour
            suffix = "AM" if hour < 12 else "PM"
            hour_12 = hour % 12 or 12
            return f"{hour_12}:{t.minute:02d} {suffix}"
        except (ValueError, TypeError):
            return str(time_val) if time_val else ""

    @api.model
    def _get_date_range(self, period, today, month=None, year=None):
        if period == "today":
            return today, today
        elif period == "yesterday":
            d = today - timedelta(days=1)
            return d, d
        elif period == "this_week":
            return today - timedelta(days=today.weekday()), today
        elif period == "this_month":
            m = month or today.month
            y = year or today.year
            _, last = monthrange(y, m)
            return date(y, m, 1), date(y, m, last)
        elif period == "last_7_days":
            return today - timedelta(days=6), today
        elif period == "last_30_days":
            return today - timedelta(days=29), today
        return today, today

    # ══════════════════════════════════════════════════════════════════════
    # Date-based source switching — live (today) vs finalized (past)
    #
    # The dashboard has two data stores:
    #
    #   LIVE      → ``attendance.device.log``  (raw biometric punches,
    #               still streaming in throughout the current day)
    #   FINALIZED → ``hr.attendance``          (settled day record, one per
    #               employee per day, engine-computed)
    #
    # Only the current calendar day is "live".  Every past day is finalized:
    # its raw punches must never be shown in place of the settled record.
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _company_today(self):
        """Return today's calendar date in the company's attendance timezone.

        The live/finalized boundary must follow the company clock, not the
        server's — otherwise a punch just before/after local midnight is
        bucketed onto the wrong day.
        """
        tz_name = self.env.company.attendance_timezone or self.env.user.tz or "UTC"
        try:
            tz = pytz_timezone(tz_name)
        except Exception:
            tz = pytz_utc
        return datetime.now(tz).date()

    @api.model
    def _is_live_date(self, d):
        """Return True when *d* is served from the LIVE (raw device log) source.

        Only the current company-calendar day is live.  Every past day is
        finalized and must be served from the settled ``hr.attendance`` record.
        """
        if not d:
            return False
        if isinstance(d, datetime):
            d = d.date()
        if isinstance(d, str):
            try:
                d = date.fromisoformat(d[:10])
            except (ValueError, TypeError):
                return False
        return d == self._company_today()

    @api.model
    def _data_source_for_date(self, d):
        """Return ``"live"`` for the current day, ``"finalized"`` for past days."""
        return "live" if self._is_live_date(d) else "finalized"

    # ══════════════════════════════════════════════════════════════════════
    # Public RPC methods for individual dashboard widgets
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def get_device_status(self):
        """Return device status list for the device status bar widget.
        Reads from ``usl.zkteco.config`` + ``attendance.device.log`` (DB).
        Falls back to the API only if no config records exist.

        Both device models live in ``usl_hr_payroll``; in a WebSocket-only
        deployment that module may not be installed.  We guard each access
        and fall through to the API, then to an empty payload, so the
        dashboard never crashes with ``KeyError``.
        """
        self._ensure_attendance_access()
        # ── Access control: device status is HR-only infrastructure info ──
        if not self._is_hr_user():
            return {
                "devices": [], "total_devices": 0,
                "online_devices": 0, "offline_devices": 0,
            }

        # Guard: usl.zkteco.config may be absent (usl_hr_payroll not installed).
        if "usl.zkteco.config" in self.env:
            devices = self.env["usl.zkteco.config"].sudo().search([("active", "=", True)])
            if devices and "attendance.device.log" in self.env:
                Log = self.env["attendance.device.log"].sudo()
                result = []
                total_online = 0
                for dev in devices:
                    total = Log.search_count([("device_id", "=", dev.name)])
                    synced = Log.search_count([
                        ("device_id", "=", dev.name),
                        ("sync_status", "=", "processed"),
                    ])
                    result.append({
                        "device_id": dev.name,
                        "device_name": dev.name,
                        "device_ip": dev.device_ip,
                        "serial_number": dev.name,
                        "port": dev.port,
                        "location": "",
                        "timezone": self.env.user.tz or self.env.company.attendance_timezone or "UTC",
                        "status": "online",
                        "model": "ZKTeco",
                        "firmware_version": "",
                        "last_sync": Log.search([
                            ("device_id", "=", dev.name),
                        ], order="processed_at desc", limit=1).processed_at or "",
                        "total_records": total,
                        "synced_records": synced,
                    })
                    total_online += 1
                return {
                    "devices": result,
                    "total_devices": len(result),
                    "online_devices": total_online,
                    "offline_devices": len(result) - total_online,
                }

        # Fallback: try the API
        client = self.env["zkteco.api.client"]
        if client.is_configured:
            data = client.fetch_device_status()
            return data if data else {"devices": [], "total_devices": 0, "online_devices": 0, "offline_devices": 0}
        return {"devices": [], "total_devices": 0, "online_devices": 0, "offline_devices": 0}

    @api.model
    def get_scenarios(self):
        """Return available test scenarios for the testing panel."""
        self._ensure_attendance_access()
        if not self._is_hr_user():
            return []
        client = self.env["zkteco.api.client"]
        if not client.is_configured:
            return []
        data = client.fetch_scenarios()
        return data.get("scenarios", []) if data else []

    @api.model
    def get_recent_activity(self, limit=20, self_service=None):
        """Return the most recent attendance punches for the activity feed.
        Reads from ``attendance.device.log`` (DB first).

        HR users see all employees; non-HR users see only their own punches.
        A ``self_service`` request is scoped to the caller's own employee
        even when the caller holds HR attendance groups.
        """
        self._ensure_attendance_access()
        # ── Access control: scope non-HR users to their own employee ──
        domain = []
        if self_service or not self._is_hr_user():
            own = self._current_employee()
            if not own:
                return []
            domain = [("employee_id", "=", own.id)]

        # The raw device log lives in ``usl_hr_payroll`` (a higher module);
        # if it isn't installed there is no activity to report.
        if "attendance.device.log" not in self.env:
            return []

        logs = self.env["attendance.device.log"].sudo().search(
            domain, order="punch_time desc", limit=limit,
        )
        if logs:
            # Deduplicate by transaction_id (same root-cause fix as get_cell_detail)
            seen = set()
            unique_logs = []
            for log in logs:
                if log.transaction_id and log.transaction_id not in seen:
                    seen.add(log.transaction_id)
                    unique_logs.append(log)
            result = []
            for log in unique_logs:
                ts, time_s, time_display, local_date = self._punch_time_strings(
                    log.punch_time, log.employee_id)
                result.append({
                    "transaction_id": log.transaction_id,
                    "employee_id": log.employee_id.id if log.employee_id else 0,
                    "employee_name": log.employee_id.name if log.employee_id else log.employee_code,
                    "punch_type": log.punch_type,
                    "verification_type": log.verification_type,
                    "device_id": log.device_id,
                    "device_name": log.device_name,
                    "sync_status": log.sync_status,
                    "timestamp": ts,
                    "date": local_date,
                    "time": time_s,
                    "time_display": time_display,
                    "department": log.employee_id.department_id.name if log.employee_id else "",
                    "designation": log.employee_id.job_title if log.employee_id else "",
                    "status": log.sync_status,
                    "employee_code": log.employee_code,
                    "role": "",
                    "grade": "",
                    "employment_type": "",
                    "barcode": log.employee_code,
                    "notes": "",
                    "created_at": self._utc_iso(log.received_at),
                })
            return result

        # Fallback: try the API
        client = self.env["zkteco.api.client"]
        if client.is_configured:
            data = client.fetch_dashboard()
            if data:
                records = data.get("recent_records", [])[:limit]
                for r in records:
                    raw_time = r.get("time") or ""
                    if raw_time and "T" in str(raw_time):
                        try:
                            t = datetime.fromisoformat(str(raw_time))
                            r["time"] = t.strftime("%H:%M:%S")
                        except (ValueError, TypeError):
                            pass
                    elif raw_time:
                        parts = str(raw_time).strip().split(":")
                        if len(parts) == 2:
                            r["time"] = f"{parts[0].zfill(2)}:{parts[1].zfill(2)}:00"
                    r["time_display"] = self._format_time_12h(r.get("time") or raw_time)
                return records
        return []

    @api.model
    def get_department_breakdown(self):
        """Return department-wise attendance summary for breakdown cards.
        Computed from ``hr.attendance`` (DB)."""
        self._ensure_attendance_access()
        # ── Access control: department breakdown is HR-only ──
        if not self._is_hr_user():
            return []

        today = fields.Datetime.now().replace(hour=0, minute=0, second=0)
        today_end = today + timedelta(days=1)
        att_today = self.env["hr.attendance"].sudo().search([
            ("check_in", ">=", today),
            ("check_in", "<", today_end),
        ])
        depts = self.env["hr.department"].sudo().search([])
        dept_emps = self.env["hr.employee"].sudo().search([
            ("department_id", "in", depts.ids),
        ])
        # Public Holidays: an employee whose *today* is a holiday is not
        # "absent" — same rule as the matrix cells.
        holiday_today = self._get_public_holiday_dates(
            dept_emps, today.date(), today.date())
        result = []
        for dept in depts:
            emp_ids = [e.id for e in dept_emps if e.department_id.id == dept.id]
            if not emp_ids:
                continue
            dept_att = att_today.filtered(lambda a: a.employee_id.id in emp_ids)
            present = len(set(dept_att.mapped("employee_id")))
            on_holiday = len(
                [e for e in emp_ids if today.date() in holiday_today.get(e, ())])
            rate = round(present / len(emp_ids) * 100, 1) if emp_ids else 0
            result.append({
                "department": dept.name,
                "total_employees": len(emp_ids),
                "present": present,
                "absent": len(emp_ids) - present - on_holiday,
                "attendance_rate": rate,
            })

        if result:
            return result

        # Fallback: try the API
        client = self.env["zkteco.api.client"]
        if client.is_configured:
            data = client.fetch_dashboard()
            return data.get("department_summary", []) if data else []
        return []

    @api.model
    def get_employee_detail(self, employee_id, month=None, year=None,
                            self_service=None):
        """Return full employee info + attendance summary + 30-day calendar.
        Reads from Odoo DB (``hr.employee`` + ``hr.attendance``).  Falls back
        to the API only if no local attendance data exists.
        """
        self._ensure_attendance_access()
        today = date.today()
        eid = int(employee_id)

        # ── Access control: a non-HR user may only read their own record ──
        # A self-service request is scoped to the caller's own employee even
        # when the caller holds HR attendance groups.
        if self_service or not self._is_hr_user():
            own = self._current_employee()
            if not own or own.id != eid:
                return None

        # ── Try DB first ────────────────────────────────────────────────
        emp = self.env["hr.employee"].sudo().browse(eid)
        if emp.exists():
            cal_start = today - timedelta(days=29)
            cal_end = today

            # Widen by one day each side for the local-date bucketing below.
            cal_atts = self.env["hr.attendance"].sudo().search([
                ("employee_id", "=", emp.id),
                ("check_in", ">=", fields.Datetime.to_string(cal_start - timedelta(days=1))),
                ("check_in", "<", fields.Datetime.to_string(cal_end + timedelta(days=2))),
            ])

            by_date: dict = {}
            for att in cal_atts:
                # Local-calendar date key — matches the matrix bucketing, so
                # early-local-morning check-ins land on their local day.
                local = self._punch_local(att.check_in, emp)
                d = str(local.date()) if local else ""
                if d:
                    by_date.setdefault(d, []).append(att)

            # Public Holidays → "holiday" (same source as the matrix cells)
            holiday_dates = self._get_public_holiday_dates(emp, cal_start, cal_end)

            calendar = []
            for i in range(30):
                d = cal_start + timedelta(days=i)
                d_str = str(d)
                day_atts = by_date.get(d_str, [])
                if d.weekday() in (4, 5):
                    status = "weekend"
                elif d in holiday_dates.get(emp.id, ()):
                    # Company-wide day off for EVERY employee — same
                    # precedence as the matrix cells.
                    status = "holiday"
                elif day_atts:
                    # Engine-computed fields — one record per day.
                    # Open records re-derived live (MC time-gate).
                    att = day_atts[0]
                    status = self._live_attendance_status(att)
                else:
                    status = "absent" if d <= today else "future"
                calendar.append({
                    "day": d.day, "date": d_str,
                    "weekday": d.strftime("%a"), "status": status,
                })

            present_days = sum(1 for d in calendar if d["status"] in ("present", "late", "early_out", "late_early", "half_day", "missing_checkout"))
            late_days = sum(1 for d in calendar if d["status"] == "late")
            absent_days = sum(1 for d in calendar if d["status"] == "absent")
            unique_days = sum(1 for d in calendar if d["status"] not in ("weekend", "future", "holiday"))

            return {
                "employee": {
                    "employee_id": emp.id,
                    "employee_code": emp.barcode or f"EMP-{emp.id:03d}",
                    "employee_name": emp.name,
                    "department": emp.department_id.name or "",
                    "designation": emp.job_title or "",
                    "role": "",
                    "barcode": emp.barcode or "",
                    "email": emp.work_email or "",
                    "phone": emp.mobile_phone or emp.work_phone or "",
                    "grade": "",
                    "employment_type": "",
                },
                "attendance": {
                    "present_days": present_days,
                    "late_days": late_days,
                    "absent_days": absent_days,
                    "unique_days": unique_days,
                },
                "calendar": calendar,
            }

        # ── API fallback ─────────────────────────────────────────────────
        client = self.env["zkteco.api.client"]
        if not client.is_configured:
            return None

        emp_data = client.fetch_employee(eid)
        if not emp_data:
            return None

        cal_start = today - timedelta(days=29)
        cal_data = client.fetch_employee_attendance(eid, start_date=cal_start, end_date=today)
        cal_records = cal_data.get("records", []) if cal_data else []
        by_date = {}
        for r in cal_records:
            d = r.get("date", "")
            if d:
                by_date.setdefault(d, []).append(r)

        calendar = []
        for i in range(30):
            d = cal_start + timedelta(days=i)
            d_str = str(d)
            day_recs = by_date.get(d_str, [])
            if d.weekday() in (4, 5):
                status = "weekend"
            elif day_recs:
                statuses = {r.get("status", "") for r in day_recs}
                if "late" in statuses: status = "late"
                elif "absent" in statuses and len(statuses) == 1: status = "absent"
                elif "half_day" in statuses: status = "half_day"
                elif "on_leave" in statuses: status = "leave"
                elif "early_out" in statuses: status = "early_out"
                else: status = "present"
            else:
                status = "absent" if d <= today else "future"
            calendar.append({"day": d.day, "date": d_str, "weekday": d.strftime("%a"), "status": status})

        present_days = sum(1 for d in calendar if d["status"] in ("present", "late", "half_day", "early_out"))
        late_days = sum(1 for d in calendar if d["status"] == "late")
        absent_days = sum(1 for d in calendar if d["status"] == "absent")
        unique_days = sum(1 for d in calendar if d["status"] not in ("weekend", "future"))

        return {
            "employee": emp_data,
            "attendance": {"present_days": present_days, "late_days": late_days, "absent_days": absent_days, "unique_days": unique_days},
            "calendar": calendar,
        }

    @api.model
    def get_cell_detail(self, employee_id, date_str, self_service=None):
        """Return all punch records for one employee on one date.

        MERGED VIEW — raw device punches and settled records are combined
        on every date, not switched by date:

          - Raw ``attendance.device.log`` punches are always included with
            their real verification method (fingerprint / face / card) and
            device.  Finalization is non-destructive, so a finalized day
            renders exactly like the live day — the nightly 03:00 job must
            never relabel device punches as "manual".
          - ``hr.attendance`` check-in/out times that have NO device punch
            behind them (an approved Manual Attendance Request, or a plain
            manual/API entry) are appended as MANUAL rows — so an approved
            manual entry is visible in the day detail on every date, live
            or finalized.
          - The mock API is the last fallback when neither store has data.
        """
        self._ensure_attendance_access()
        try:
            d = datetime.strptime(date_str, "%Y-%m-%d")
        except (ValueError, TypeError):
            return []
        day_end = d + timedelta(days=1)
        try:
            eid = int(employee_id)
        except (ValueError, TypeError):
            return []

        # ── Access control: a non-HR user may only read their own day ──
        # A self-service request is scoped to the caller's own employee even
        # when the caller holds HR attendance groups.
        if self_service or not self._is_hr_user():
            own = self._current_employee()
            if not own or own.id != eid:
                return []

        # A validated Time Off day leads the detail with its type — the
        # punch list stays the audit trail, the leave banner explains the
        # Lv/SL cell ("Sick Leave (USL) (2026-09-01 → 2026-09-03)").
        leave_rows = self._cell_detail_leave_row(eid, d)

        # Raw device punches stay the primary detail on EVERY date (live
        # and finalized): the finalization job is non-destructive, so the
        # audit trail with the real verification method and device survives
        # settlement and keeps rendering after the nightly 03:00 cron.
        device_rows = self._cell_detail_from_device_log(eid, d, day_end)

        # Settled / manual ``hr.attendance`` rows supplement the device
        # punches — check-in/out times already covered by a raw punch are
        # skipped, everything else (an approved Manual Attendance Request)
        # becomes a visible MANUAL row.
        att_rows = self._cell_detail_from_attendance(
            eid, d, day_end, date_str, device_rows=device_rows)

        if leave_rows or device_rows or att_rows:
            return sorted(
                leave_rows + device_rows + att_rows,
                key=lambda r: r.get("timestamp") or "",
            )
        # Neither store has data for the day — mock API (testing bridge).
        return self._cell_detail_from_api(eid, date_str)

    @api.model
    def _cell_detail_from_device_log(self, eid, d, day_end):
        """Raw ``attendance.device.log`` punches for one employee on one day.

        The query window is the company-local calendar day (never a naive
        ``punch_time::date = d``), and every emitted time string is the
        company/employee-local wall clock — the stored ``punch_time`` stays
        naive UTC.
        """
        if "attendance.device.log" not in self.env:
            return []
        start_utc, end_utc = self._local_day_utc_window(d.date())
        logs = self.env["attendance.device.log"].sudo().search([
            ("employee_id", "=", eid),
            ("punch_time", ">=", start_utc),
            ("punch_time", "<", end_utc),
        ], order="punch_time asc")
        if not logs:
            return []
        seen: set = set()
        unique_logs: list = []
        for log in logs:
            if log.transaction_id and log.transaction_id not in seen:
                seen.add(log.transaction_id)
                unique_logs.append(log)
        # Derive IN / BREAK / OUT from chronological position (the same rule
        # ``_derive_day_structure`` uses), so the live cell shows the business
        # classification — never the raw untyped ``check_in`` of every scan.
        roles = self.env["attendance.sync.service"]._classify_day_punches(unique_logs)
        result = []
        for log in unique_logs:
            ts, time_s, time_display, _local_date = self._punch_time_strings(
                log.punch_time, log.employee_id)
            result.append({
                "transaction_id": log.transaction_id,
                "device_id": log.device_id,
                "device_name": log.device_name,
                "punch_type": roles.get(log.id, log.punch_type),
                "verification_type": log.verification_type,
                "sync_status": log.sync_status,
                "timestamp": ts,
                "time": time_s,
                "time_display": time_display,
                "date": str(d.date()),
                "notes": log.processing_notes or "",
                "store": "device_log",
            })
        return result

    @api.model
    def _cell_detail_from_api(self, eid, date_str):
        """Mock API punches for one employee on one day (testing bridge only)."""
        client = self.env["zkteco.api.client"]
        if not client.is_configured:
            return []
        data = client.fetch_attendance(date_str, date_str, employee_id=eid)
        if not data:
            return []
        records = data.get("records", [])
        if not records:  # only return if the API has actual data
            return []
        for r in records:
            raw_time = r.get("time") or ""
            if raw_time and "T" in str(raw_time):
                try:
                    t = datetime.fromisoformat(str(raw_time))
                    r["time"] = t.strftime("%H:%M:%S")
                except (ValueError, TypeError):
                    pass
            elif raw_time:
                parts = str(raw_time).strip().split(":")
                if len(parts) == 2:
                    r["time"] = f"{parts[0].zfill(2)}:{parts[1].zfill(2)}:00"
            r["time_display"] = self._format_time_12h(r.get("time") or raw_time)
            r["store"] = "api"
        return records

    # Settlement copies the first/last punch timestamps exactly, so a small
    # tolerance is enough to recognise a settled time as device-derived.
    _DEVICE_MATCH_TOLERANCE_SECONDS = 120

    @api.model
    def _cell_detail_from_attendance(self, eid, d, day_end, date_str,
                                     device_rows=None):
        """Settled ``hr.attendance`` records (finalized, or live fallback).

        A check-in/out that is covered by a raw device punch (within
        ``_DEVICE_MATCH_TOLERANCE_SECONDS``) is skipped — the device row
        already renders that time with its real verification method and
        device.  Only times with NO device punch behind them are emitted
        as MANUAL rows, which is what an approved Manual Attendance
        Request produces.  ``device_rows`` are the rows
        ``_cell_detail_from_device_log`` returned for the same day.
        """
        start_utc, end_utc = self._local_day_utc_window(d.date())
        att_recs = self.env["hr.attendance"].sudo().search([
            ("employee_id", "=", eid),
            ("check_in", ">=", fields.Datetime.to_string(start_utc)),
            ("check_in", "<", fields.Datetime.to_string(end_utc)),
        ], order="check_in asc")
        if not att_recs:
            return []

        device_punch_times = []
        for row in device_rows or []:
            try:
                device_punch_times.append(datetime.fromisoformat(
                    row.get("timestamp") or "").replace(tzinfo=None))
            except (ValueError, TypeError):
                continue

        def _device_covered(utc_dt):
            return any(
                abs((utc_dt - punch).total_seconds())
                <= self._DEVICE_MATCH_TOLERANCE_SECONDS
                for punch in device_punch_times
            )

        result = []
        for att in att_recs:
            employee = att.employee_id
            # Emit a "check_in" row
            if att.check_in and not _device_covered(att.check_in):
                local_dt = self._utc_to_local(att.check_in, employee)
                local_time = local_dt.time() if local_dt else None
                result.append({
                    "transaction_id": f"att-{att.id}-in",
                    "device_id": "",
                    "device_name": "Manual / API",
                    "punch_type": "check_in",
                    "verification_type": "manual",
                    "sync_status": "processed",
                    "timestamp": self._utc_iso(att.check_in),
                    "time": (local_time.strftime("%H:%M:%S")
                             if local_time else ""),
                    "time_display": (self._format_time_12h(
                        local_time.strftime("%H:%M:%S"))
                        if local_time else ""),
                    "date": date_str,
                    "notes": "Manual attendance entry",
                    "store": "attendance",
                })
            # Emit a "check_out" row when present
            if att.check_out and not _device_covered(att.check_out):
                local_dt = self._utc_to_local(att.check_out, employee)
                local_time = local_dt.time() if local_dt else None
                result.append({
                    "transaction_id": f"att-{att.id}-out",
                    "device_id": "",
                    "device_name": "Manual / API",
                    "punch_type": "check_out",
                    "verification_type": "manual",
                    "sync_status": "processed",
                    "timestamp": self._utc_iso(att.check_out),
                    "time": (local_time.strftime("%H:%M:%S")
                             if local_time else ""),
                    "time_display": (self._format_time_12h(
                        local_time.strftime("%H:%M:%S"))
                        if local_time else ""),
                    "date": date_str,
                    "notes": "Manual attendance entry",
                    "store": "attendance",
                })
        return result

    @api.model
    def trigger_test_scenario(self, scenario, employee_id, date_str=None):
        """Generate a test scenario via the mock API."""
        self._ensure_attendance_access()
        if not self._is_hr_user():
            return {"success": False, "message": "Not permitted."}
        client = self.env["zkteco.api.client"]
        if not client.is_configured:
            return {"success": False, "message": "Mock API not configured."}
        result = client.post_scenario(scenario, int(employee_id), date_str)
        return result if result else {"success": False, "message": "API call failed."}

    @api.model
    def generate_mock_records(self, **params):
        """Generate mock attendance data via the mock API."""
        if not self._is_hr_user():
            return {"success": False, "message": "Not permitted."}
        client = self.env["zkteco.api.client"]
        if not client.is_configured:
            return {"success": False, "message": "Mock API not configured."}
        # Cast numeric params
        clean: dict = {}
        for key, val in params.items():
            if val is None or val == "":
                continue
            if key in ("employee_ids",) and isinstance(val, str):
                try:
                    clean[key] = [int(x.strip()) for x in val.split(",") if x.strip()]
                except ValueError:
                    clean[key] = val
            elif key in ("num_days", "seed") and val is not None:
                try:
                    clean[key] = int(val)
                except (ValueError, TypeError):
                    clean[key] = val
            elif key in ("include_breaks", "include_overtime"):
                clean[key] = str(val).lower() in ("true", "1", "yes")
            else:
                clean[key] = val
        result = client.post_mock_data(clean)
        return result if result else {"success": False, "message": "API call failed."}

    @api.model
    def reset_mock_records(self):
        """Clear all mock attendance data."""
        if not self._is_hr_user():
            return {"success": False, "message": "Not permitted."}
        client = self.env["zkteco.api.client"]
        if not client.is_configured:
            return {"success": False, "message": "Mock API not configured."}
        result = client.post_reset()
        return result if result else {"success": False, "message": "API call failed."}

    # ══════════════════════════════════════════════════════════════════════
    # Selective-refresh helpers — used by the real-time bus subscriber
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def get_kpi_summary(self, period="today", department_id=None,
                        employee_id=None, month=None, year=None,
                        role=None, designation=None, status=None,
                        punch_type=None, device_id=None,
                        job_position_id=None, job_title=None,
                        self_service=None):
        """Return only the KPI dict — lightweight subset of ``get_dashboard_data``.

        Called by the JS dashboard when a bus event is received, so only the
        KPI cards are re-computed without reloading the entire matrix.  The
        KPIs come from the SAME filtered code path as the full dashboard
        (``_get_dashboard_from_db``), so a filter can never make the
        summary cards disagree with the matrix.

        ``self_service=True`` scopes the KPIs to the caller's own employee
        even when the caller holds HR attendance groups.
        """
        self._ensure_attendance_access()
        # ── Access control: non-HR users are scoped to their own record ──
        is_self_service, employee_id = self._resolve_viewer(
            employee_id, self_service=self_service,
        )
        if is_self_service:
            department_id = None
            role = designation = status = None
            job_position_id = job_title = None
            if not employee_id:
                # Unlinked self-service viewer: never fall through to the
                # company-wide pool below — return the same zeroed KPIs the
                # empty dashboard payload uses.
                return {"kpi": {
                    "total_employees": 0, "present_today": 0,
                    "absent_today": 0, "late_today": 0, "on_leave_today": 0,
                    "total_hours_today": 0.0, "avg_hours_today": 0.0,
                    "attendance_rate": 0,
                }}

        result = self._get_dashboard_from_db(
            period, department_id, employee_id, month, year,
            role=role, designation=designation, status=status,
            punch_type=punch_type, device_id=device_id,
            job_position_id=job_position_id, job_title=job_title,
            self_service=is_self_service,
        )
        return {"kpi": result["kpi"]}

    @api.model
    def get_employee_status(self, employee_id, month=None, year=None,
                            self_service=None):
        """Return a single employee's matrix row for the current month.

        Called after a bus event so only the affected employee's row is
        recomputed in the attendance matrix.
        """
        self._ensure_attendance_access()
        today = date.today()
        month = int(month) if month else today.month
        year = int(year) if year else today.year
        eid = int(employee_id) if employee_id else 0
        if not eid:
            return {"employee": None}

        # ── Access control: a non-HR user may only read their own row ──
        # A self-service request is scoped to the caller's own employee even
        # when the caller holds HR attendance groups.
        if self_service or not self._is_hr_user():
            own = self._current_employee()
            if not own or own.id != eid:
                return {"employee": None}

        emp = self.env["hr.employee"].sudo().browse(eid)
        if not emp.exists():
            return {"employee": None}

        # Guard: the employee must belong to one of the user's allowed
        # companies.  The bus broadcasts events globally, but the RPC
        # must not return data for employees outside the user's scope.
        allowed_companies = self.env.companies.ids
        if emp.company_id.id not in allowed_companies:
            return {"employee": None}

        # ── Per-process row cache (same token scheme as the dashboard) ──
        # The row is NOT a subset of the dashboard payload (leave cells
        # differ, no day-filter blanking, month-scoped), so it gets its own
        # cache rather than reuse.  All access guards above stay uncached.
        row_key = row_token = None
        if self._dashboard_cache_enabled():
            row_key = (
                self.env.cr.dbname, "emprow_v1", eid, month, year,
                tuple(sorted(self.env.companies.ids)), today,
            )
            row_token = self.env["attendance.redis.service"]\
                .get_last_update_timestamp()
            cached_row = _employee_row_cache.get(row_key, row_token)
            if cached_row is not None:
                return {"employee": dict(cached_row)}

        _, last_day = monthrange(year, month)
        month_start = date(year, month, 1)
        month_end = date(year, month, last_day)

        matrix_dates = [
            month_start + timedelta(days=i)
            for i in range((month_end - month_start).days + 1)
        ]

        # Widen the UTC window by one day each side — day matching below is
        # on the company-LOCAL calendar date (see the matrix path).
        att_recs = self.env["hr.attendance"].sudo().search([
            ("employee_id", "=", emp.id),
            ("check_in", ">=", fields.Datetime.to_string(month_start - timedelta(days=1))),
            ("check_in", "<", fields.Datetime.to_string(month_end + timedelta(days=2))),
        ])

        leaves = self.env["hr.leave"].sudo().search([
            ("state", "=", "validate"),
            ("employee_id", "=", emp.id),
            ("date_from", "<", fields.Datetime.to_string(month_end + timedelta(days=1))),
            ("date_to", ">=", fields.Datetime.to_string(month_start)),
        ]) if "hr.leave" in self.env else self.env["hr.attendance"].browse()

        # Public Holidays → "holiday" (same source and precedence as the
        # matrix cells — a bus refresh must not regress an H to Absent).
        holiday_dates = self._get_public_holiday_dates(emp, month_start, month_end)

        daily_status = {}
        total_worked = 0.0
        present_days = 0
        absent_days = 0
        leave_days = 0
        holiday_days = 0

        for d in matrix_dates:
            if d > today:
                daily_status[d.day] = {"status": "future", "hours": 0, "overtime": 0}
                continue
            if self._is_non_working_day(emp, d):
                daily_status[d.day] = {"status": "weekend", "hours": 0, "overtime": 0}
                continue

            on_leave = any(
                self._punch_local(l.date_from, l.employee_id).date() <= d <=
                self._punch_local(l.date_to, l.employee_id).date()
                for l in leaves
            )

            # Company-LOCAL calendar-date matching (same rule as the matrix
            # path) — a raw UTC day window put 00:00-06:00 local check-ins
            # on the previous day.
            day_atts = att_recs.filtered(
                lambda a: a.check_in
                and self._punch_local(a.check_in, emp).date() == d
            )
            is_holiday = d in holiday_dates.get(emp.id, ())

            if is_holiday:
                # A Public Holiday is a company-wide day off for EVERY
                # employee — same precedence as the matrix cells.
                daily_status[d.day] = {"status": "holiday", "hours": 0, "overtime": 0}
                holiday_days += 1
            elif on_leave and day_atts:
                daily_status[d.day] = {"status": "leave", "hours": 0, "overtime": 0}
                leave_days += 1
            elif day_atts:
                # Engine-computed fields — one record per day.
                # Open records re-derived live (MC time-gate).
                att = day_atts[0]
                worked = att.worked_hours or 0.0
                overtime = round((att.overtime_minutes or 0) / 60.0, 1)
                status = self._live_attendance_status(att)

                daily_status[d.day] = {
                    "status": status, "hours": round(worked, 1),
                    "overtime": overtime,
                }
                total_worked += worked
                present_days += 1
            elif on_leave:
                daily_status[d.day] = {"status": "leave", "hours": 0, "overtime": 0}
                leave_days += 1
            else:
                daily_status[d.day] = {"status": "absent", "hours": 0, "overtime": 0}
                absent_days += 1

        employee_row = {
            "id": emp.id,
            "name": emp.name,
            "designation": emp.job_title or "",
            "department": emp.department_id.name or "",
            "avatar_url": f"/web/image/hr.employee/{emp.id}/avatar_128",
            "daily_status": daily_status,
            "worked_hours": round(total_worked, 1),
            "present_days": present_days,
            "absent_days": absent_days,
            "leave_days": leave_days,
            "holiday_days": holiday_days,
        }
        if row_key is not None:
            _employee_row_cache.set(row_key, row_token, employee_row)
        return {"employee": employee_row}

    # ══════════════════════════════════════════════════════════════════════
    # Real-time Redis poll endpoint (backward-compat — kept for fallback)
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def check_for_updates(self, last_known_timestamp=None):
        """Return whether new attendance data is available since *last_known_timestamp*.

        The JS dashboard calls this every 5 seconds.  It reads a single Redis
        key (``attendance:last_update``) and compares timestamps — no heavy
        query.  Returns ``has_updates: true`` when the dashboard should
        re-fetch, along with the new timestamp.

        When Redis is unavailable the method returns ``has_updates: None``
        so the front-end can fall back to periodic full refresh.
        """
        self._ensure_attendance_access()
        service = self.env["attendance.redis.service"]
        latest = service.get_last_update_timestamp()
        if latest is None:
            # Redis unavailable — tell the front-end to fall back to a
            # slower polling interval and let the user refresh manually.
            return {
                "has_updates": None,
                "latest_timestamp": None,
                "message": "redis_unavailable",
            }

        has_updates = (
            not last_known_timestamp
            or latest > last_known_timestamp
        )
        return {
            "has_updates": has_updates,
            "latest_timestamp": latest,
        }
