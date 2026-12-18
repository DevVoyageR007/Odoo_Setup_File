"""HTTP client for the Mock ZKTeco Attendance API.

Reads the API base URL from ir.config_parameter key `attendance.api_url`
and exposes typed fetch methods that return parsed JSON (or None on failure).

Usage from any model::

    client = self.env["zkteco.api.client"]
    if client.is_configured:
        dashboard = client.fetch_dashboard()
        ...
"""

from __future__ import annotations

import json as _json
import logging
from datetime import date, datetime, timedelta
from typing import Optional

from odoo import models

_logger = logging.getLogger(__name__)

try:
    import requests

    HAS_REQUESTS = True
except ImportError:
    HAS_REQUESTS = False
    import urllib.error
    import urllib.request
    from urllib.parse import urlencode as _urlencode


class ZktecoApiClient(models.AbstractModel):
    _name = "zkteco.api.client"
    _description = "ZKTeco Mock API HTTP Client"

    # ── Configuration ──────────────────────────────────────────────────────

    @property
    def api_url(self) -> str:
        """Return the mock API base URL, or empty string if not configured."""
        base = (
            self.env["ir.config_parameter"]
            .sudo()
            .get_param("attendance.api_url", "")
        )
        return base.rstrip("/") if base else ""

    @property
    def is_configured(self) -> bool:
        return bool(self.api_url)

    # ── Low-level HTTP ─────────────────────────────────────────────────────

    def _get(self, endpoint: str, params: Optional[dict] = None) -> Optional[dict]:
        """GET *endpoint* from the mock API.  Returns parsed JSON or ``None``."""
        if not self.api_url:
            return None
        url = f"{self.api_url}{endpoint}"
        try:
            if HAS_REQUESTS:
                resp = requests.get(url, params=params, timeout=10)
                resp.raise_for_status()
                return resp.json()
            else:
                # stdlib fallback — works everywhere without extra deps
                query = f"?{_urlencode(params)}" if params else ""
                with urllib.request.urlopen(f"{url}{query}", timeout=10) as resp:
                    body = resp.read().decode("utf-8")
                return _json.loads(body)
        except Exception as exc:
            _logger.warning("ZKTeco API call failed: %s params=%s — %s", url, params, exc)
            return None

    def _post(self, endpoint: str, body: Optional[dict] = None) -> Optional[dict]:
        """POST *endpoint* to the mock API.  Returns parsed JSON or ``None``."""
        if not self.api_url:
            return None
        url = f"{self.api_url}{endpoint}"
        payload = _json.dumps(body or {}).encode("utf-8")
        try:
            if HAS_REQUESTS:
                resp = requests.post(url, data=payload, timeout=10, headers={
                    "Content-Type": "application/json",
                })
                resp.raise_for_status()
                return resp.json()
            else:
                req = urllib.request.Request(
                    url, data=payload,
                    headers={"Content-Type": "application/json"},
                )
                with urllib.request.urlopen(req, timeout=10) as resp:
                    return _json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            _logger.warning("ZKTeco API POST failed: %s body=%s — %s", url, body, exc)
            return None

    # ── Public API wrappers ────────────────────────────────────────────────

    def fetch_employees(self) -> Optional[dict]:
        """``GET /api/v1/employees`` — all employees."""
        return self._get("/api/v1/employees")

    def fetch_employee(self, employee_id: int) -> Optional[dict]:
        """``GET /api/v1/employees/{id}`` — single employee."""
        return self._get(f"/api/v1/employees/{employee_id}")

    def fetch_dashboard(self) -> Optional[dict]:
        """``GET /api/v1/dashboard`` — today's KPIs + department summary."""
        return self._get("/api/v1/dashboard")

    def fetch_attendance(
        self,
        start_date,
        end_date,
        **filters,
    ) -> Optional[dict]:
        """``GET /api/v1/attendance`` — all attendance records in date range.

        *start_date* / *end_date* may be ``date`` objects or ISO strings.
        Automatically paginates across all pages so callers never get
        truncated results.
        """
        base_params: dict = {
            "start_date": str(start_date),
            "end_date": str(end_date),
            "page_size": 1000,
        }
        base_params.update({k: v for k, v in filters.items() if v})

        all_records: list[dict] = []
        page = 1
        while True:
            params = {**base_params, "page": page}
            data = self._get("/api/v1/attendance", params)
            if not data:
                break
            all_records.extend(data.get("records", []))
            if page >= data.get("total_pages", 1):
                break
            page += 1

        return {
            "count": len(all_records),
            "page": 1,
            "page_size": len(all_records),
            "total_pages": 1,
            "records": all_records,
        }

    def fetch_today_attendance(self) -> Optional[dict]:
        """``GET /api/v1/attendance/today`` — today's records."""
        return self._get("/api/v1/attendance/today")

    def fetch_filters(self) -> Optional[dict]:
        """``GET /api/v1/filters`` — departments, roles, designations, etc."""
        return self._get("/api/v1/filters")

    # ── Device Endpoints ──────────────────────────────────────────────────

    def fetch_device_status(self) -> Optional[dict]:
        """``GET /api/v1/device/status`` — all device statuses."""
        return self._get("/api/v1/device/status")

    # ── Employee Detail ───────────────────────────────────────────────────

    def fetch_employee_attendance(
        self,
        employee_id: int,
        start_date=None,
        end_date=None,
        month=None,
    ) -> Optional[dict]:
        """``GET /api/v1/attendance/employee/{id}`` — employee + summary."""
        params = {}
        if start_date:
            params["start_date"] = str(start_date)
        if end_date:
            params["end_date"] = str(end_date)
        if month:
            params["month"] = month
        return self._get(
            f"/api/v1/attendance/employee/{employee_id}",
            params if params else None,
        )

    # ── Test Scenarios ────────────────────────────────────────────────────

    def fetch_scenarios(self) -> Optional[dict]:
        """``GET /api/v1/scenarios`` — list available test scenarios."""
        return self._get("/api/v1/scenarios")

    def post_scenario(
        self,
        scenario: str,
        employee_id: int,
        target_date: Optional[str] = None,
    ) -> Optional[dict]:
        """``POST /api/v1/attendance/scenario`` — generate a test scenario."""
        body: dict = {"scenario": scenario, "employee_id": employee_id}
        if target_date:
            body["target_date"] = target_date
        return self._post("/api/v1/attendance/scenario", body)

    def post_mock_data(self, params: dict) -> Optional[dict]:
        """``POST /api/v1/attendance/mock`` — generate mock attendance data."""
        return self._post("/api/v1/attendance/mock", params)

    def post_reset(self) -> Optional[dict]:
        """``POST /api/v1/attendance/reset`` — clear all mock data."""
        return self._post("/api/v1/attendance/reset")

    # ── Helpers for Odoo-side consumers ────────────────────────────────────

    def compute_hours_from_records(self, records: list[dict]) -> float:
        """Return total worked hours for a list of punch records.

        Pairs *check_in*/*check_out* (and overtime/break in/out) chronologically
        and sums the durations.
        """
        if not records:
            return 0.0
        sorted_recs = sorted(
            records,
            key=lambda r: r.get("timestamp") or "",
        )
        total_secs = 0.0
        in_dt: Optional[datetime] = None

        for rec in sorted_recs:
            ts = rec.get("timestamp") or ""
            pt = rec.get("punch_type", "")
            if not ts:
                continue
            try:
                dt = datetime.fromisoformat(ts)
            except (ValueError, TypeError):
                continue

            if pt in ("check_in", "break_in", "overtime_in") and in_dt is None:
                in_dt = dt
            elif pt in ("check_out", "break_out", "overtime_out") and in_dt is not None:
                duration = (dt - in_dt).total_seconds()
                if duration > 0:
                    total_secs += duration
                in_dt = None

        return round(total_secs / 3600.0, 1)
