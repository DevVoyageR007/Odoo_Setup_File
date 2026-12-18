"""Phase 7 — previous-day attendance finalization.

Guarantees under test:

  - The previous-day boundary is computed in the company timezone (Dhaka),
    never a naive UTC ``date = yesterday``.
  - Today is never finalized.
  - Raw middleware punches (all ``check_in``) are collapsed into ONE settled
    ``hr.attendance`` per employee/day with IN/OUT/BREAK derived chronologically.
  - Missing check-out is never fabricated.
  - Unknown PINs are never mapped to random employees; raw events are kept.
  - Duplicate raw events never produce duplicate attendance.
  - Finalization is idempotent (safe to re-run) and survives partial failure.
"""

from datetime import date, datetime, time, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_finalization")
class TestAttendanceFinalization(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Isolate this suite from pre-existing rows in the shared test DB
        # (``usl_erp_test`` mirrors production and already holds device logs).
        # Rolled back at the end of the class, so this never mutates real data.
        cls.env["hr.attendance"].sudo().search([]).unlink()
        cls.env["attendance.device.log"].sudo().search([]).unlink()

        cls.company = cls.env.ref("base.main_company")

        # Dhaka calendar (09:00–18:00) on the main company — drives both the
        # finalization date window and the engine's timezone.
        cls.calendar = cls.env["resource.calendar"].create({
            "name": "BD Finalization Calendar (09:00-18:00)",
            "company_id": cls.company.id,
            "tz": "Asia/Dhaka",
            "hours_per_day": 9.0,
        })
        for dayofweek in ("0", "1", "2", "3", "4", "5", "6"):
            cls.env["resource.calendar.attendance"].create({
                "name": "BD Work",
                "calendar_id": cls.calendar.id,
                "dayofweek": dayofweek,
                "hour_from": 9.0,
                "hour_to": 18.0,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar.id

        cls.emp_a = cls.env["hr.employee"].create({
            "name": "Finalization Emp A", "barcode": "998001",
            "company_id": cls.company.id,
        })
        cls.emp_b = cls.env["hr.employee"].create({
            "name": "Finalization Emp B", "barcode": "998002",
            "company_id": cls.company.id,
        })
        cls.emp_bad = cls.env["hr.employee"].create({
            "name": "Finalization Emp Bad", "barcode": "998003",
            "company_id": cls.company.id,
        })

        cls.svc = cls.env["usl.attendance.finalization.service"]
        # Fixed "now": 03:00 AM Dhaka on 13 Aug 2026 → today = 13, previous = 12.
        cls.now = datetime(2026, 8, 13, 3, 0)
        cls.day = date(2026, 8, 12)

    # ── Helpers ───────────────────────────────────────────────────────────

    def _utc(self, y, m, d, hh, mm, tz_name="Asia/Dhaka"):
        """Naive UTC datetime from a local Dhaka wall-clock time."""
        local_tz = pytz_timezone(tz_name)
        local_dt = local_tz.localize(datetime(y, m, d, hh, mm))
        return local_dt.astimezone(pytz_utc).replace(tzinfo=None)

    def _log(self, tx, emp, y, m, d, hh, mm):
        """Create a middleware_api device log (untyped ``check_in``)."""
        return self.env["attendance.device.log"].create({
            "transaction_id": tx,
            "device_id": "DEV-FIN",
            "employee_code": emp.barcode,
            "employee_id": emp.id,
            "punch_time": self._utc(y, m, d, hh, mm),
            "punch_type": "check_in",
            "source": "middleware_api",
        })

    def _day_attendance(self, emp):
        return self.env["hr.attendance"].search([
            ("employee_id", "=", emp.id),
            ("finalization_date", "=", self.day),
        ])

    # ══════════════════════════════════════════════════════════════════════
    # Date / timezone
    # ══════════════════════════════════════════════════════════════════════

    def test_01_previous_day_calculation(self):
        """03:00 AM on 13 Aug → previous company day is 12 Aug."""
        self.assertEqual(self.svc._local_today(self.company, self.now), date(2026, 8, 13))
        self.assertEqual(self.svc._previous_day(self.company, self.now), date(2026, 8, 12))

    def test_02_today_and_future_are_never_finalized(self):
        """finalize_date refuses today and future dates."""
        today = self.svc.finalize_date(self.company, local_date=date(2026, 8, 13), now=self.now)
        self.assertEqual(today["status"], "error")
        future = self.svc.finalize_date(self.company, local_date=date(2026, 8, 14), now=self.now)
        self.assertEqual(future["status"], "error")
        # Nothing was written.
        self.assertEqual(self.env["hr.attendance"].search_count(
            [("finalization_date", "in", (date(2026, 8, 13), date(2026, 8, 14)))]), 0)

    def test_03_dhaka_timezone_boundary(self):
        """Events at the Dhaka midnight boundary land on the correct local day."""
        self._log("tz-a", self.emp_a, 2026, 8, 11, 23, 59)   # → 11 Aug
        self._log("tz-b", self.emp_a, 2026, 8, 12, 0, 0)     # → 12 Aug
        self._log("tz-c", self.emp_a, 2026, 8, 12, 23, 59)   # → 12 Aug
        self._log("tz-d", self.emp_a, 2026, 8, 13, 0, 0)     # → 13 Aug

        result = self.svc.finalize_date(self.company, local_date=self.day, now=self.now)
        self.assertEqual(result["status"], "success")
        self.assertEqual(result["raw_events_processed"], 2)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.check_in, self._utc(2026, 8, 12, 0, 0))
        self.assertEqual(att.check_out, self._utc(2026, 8, 12, 23, 59))

    # ══════════════════════════════════════════════════════════════════════
    # Punch interpretation
    # ══════════════════════════════════════════════════════════════════════

    def test_04_single_in_out(self):
        """09:00–18:00 → check_in 09:00, check_out 18:00, no break."""
        self._log("s-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("s-out", self.emp_a, 2026, 8, 12, 18, 0)
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.check_in, self._utc(2026, 8, 12, 9, 0))
        self.assertEqual(att.check_out, self._utc(2026, 8, 12, 18, 0))
        self.assertEqual(att.break_minutes, 0)

    def test_05_in_out_in_out_break(self):
        """09:00/13:00/14:00/18:00 → break 0 (derivation removed), 9h worked."""
        self._log("b-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("b-b1", self.emp_a, 2026, 8, 12, 13, 0)
        self._log("b-b2", self.emp_a, 2026, 8, 12, 14, 0)
        self._log("b-out", self.emp_a, 2026, 8, 12, 18, 0)
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.break_minutes, 0)
        self.assertEqual(att.worked_hours, 9.0)

    def test_06_multiple_breaks(self):
        """Six untyped punches → break 0 (derivation removed)."""
        self._log("m-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("m-b1", self.emp_a, 2026, 8, 12, 13, 0)
        self._log("m-b2", self.emp_a, 2026, 8, 12, 14, 0)
        self._log("m-b3", self.emp_a, 2026, 8, 12, 15, 30)
        self._log("m-b4", self.emp_a, 2026, 8, 12, 16, 0)
        self._log("m-out", self.emp_a, 2026, 8, 12, 18, 0)
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.break_minutes, 0)

    def test_07_missing_checkout_not_fabricated(self):
        """A lone 09:00 punch → no check_out is invented."""
        self._log("o-in", self.emp_a, 2026, 8, 12, 9, 0)
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.check_in, self._utc(2026, 8, 12, 9, 0))
        self.assertFalse(att.check_out)
        self.assertEqual(att.attendance_status, "missing_checkout")

    # ══════════════════════════════════════════════════════════════════════
    # Data safety
    # ══════════════════════════════════════════════════════════════════════

    def test_08_unknown_pin_retained_no_random_mapping(self):
        """An unresolved event stays as raw log, never mapped to an employee."""
        self.env["attendance.device.log"].create({
            "transaction_id": "unknown-1",
            "device_id": "DEV-FIN",
            "employee_code": "999999",          # no employee has this barcode
            "employee_id": False,
            "punch_time": self._utc(2026, 8, 12, 9, 0),
            "punch_type": "check_in",
            "source": "middleware_api",
        })
        result = self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        self.assertEqual(result["unmatched_events"], 1)
        # Raw event is retained.
        log = self.env["attendance.device.log"].search([("transaction_id", "=", "unknown-1")])
        self.assertEqual(len(log), 1)
        self.assertFalse(log.employee_id)
        # No attendance was created for anyone.
        self.assertEqual(self.env["hr.attendance"].search_count([]), 0)

    def test_09_duplicate_raw_event_no_duplicate_attendance(self):
        """Duplicate raw punches (same scan twice) → still exactly one record."""
        self._log("d-1", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("d-2", self.emp_a, 2026, 8, 12, 9, 0)   # duplicate scan
        self._log("d-3", self.emp_a, 2026, 8, 12, 18, 0)
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.check_in, self._utc(2026, 8, 12, 9, 0))
        self.assertEqual(att.check_out, self._utc(2026, 8, 12, 18, 0))

    def test_10_finalization_rerun_idempotent(self):
        """Running finalization twice yields the same single record."""
        self._log("r-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("r-b1", self.emp_a, 2026, 8, 12, 13, 0)
        self._log("r-b2", self.emp_a, 2026, 8, 12, 14, 0)
        self._log("r-out", self.emp_a, 2026, 8, 12, 18, 0)

        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        atts = self._day_attendance(self.emp_a)
        self.assertEqual(len(atts), 1)
        self.assertEqual(atts.break_minutes, 0)

    def test_11_partial_failure_retry_safe(self):
        """One employee failing does not corrupt others; retry recovers."""
        self._log("f-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("f-out", self.emp_a, 2026, 8, 12, 18, 0)
        self._log("g-in", self.emp_bad, 2026, 8, 12, 9, 0)
        self._log("g-out", self.emp_bad, 2026, 8, 12, 18, 0)

        svc_model = type(self.env["attendance.reconciliation"])
        original = svc_model._settle_employee_day
        bad_id = self.emp_bad.id

        def flaky(self_, employee, local_date, check_in, check_out,
                  break_minutes, start_utc, end_utc, collapsed_times=None):
            if employee.id == bad_id:
                raise RuntimeError("simulated partial failure")
            return original(self_, employee, local_date, check_in, check_out,
                            break_minutes, start_utc, end_utc,
                            collapsed_times=collapsed_times)

        svc_model._settle_employee_day = flaky
        try:
            result = self.svc.finalize_date(self.company, local_date=self.day, now=self.now)
        finally:
            svc_model._settle_employee_day = original

        self.assertEqual(result["status"], "partial")
        self.assertEqual(result["failed_records"], 1)
        self.assertEqual(result["successful_records"], 1)

        state = self.env["usl.attendance.finalization.state"].search([
            ("company_id", "=", self.company.id), ("date", "=", self.day)])
        self.assertEqual(state.state, "partial")
        self.assertEqual(state.failed_records, 1)
        self.assertTrue(state.error_details)

        # Retry (failure cleared) → success, still one record per employee.
        result2 = self.svc.finalize_date(self.company, local_date=self.day, now=self.now)
        self.assertEqual(result2["status"], "success")
        self.assertEqual(result2["successful_records"], 2)
        self.assertEqual(len(self._day_attendance(self.emp_a)), 1)
        self.assertEqual(len(self._day_attendance(self.emp_bad)), 1)

    # ══════════════════════════════════════════════════════════════════════
    # Middleware-specific + dashboard/Redis independence
    # ══════════════════════════════════════════════════════════════════════

    def test_12_middleware_source_finalized_through_shared_logic(self):
        """Only ``source == middleware_api`` events are settled; api_pull is
        excluded (it is the legacy path's responsibility)."""
        self._log("mw-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("mw-out", self.emp_a, 2026, 8, 12, 18, 0)
        # A same-day api_pull event must NOT be pulled into middleware finalization.
        self.env["attendance.device.log"].create({
            "transaction_id": "legacy-1",
            "device_id": "DEV-LEGACY",
            "employee_code": self.emp_a.barcode,
            "employee_id": self.emp_a.id,
            "punch_time": self._utc(2026, 8, 12, 7, 0),
            "punch_type": "check_in",
            "source": "api_pull",
        })

        result = self.svc.finalize_date(self.company, local_date=self.day, now=self.now)
        self.assertEqual(result["raw_events_processed"], 2)  # only the 2 middleware events

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.check_in, self._utc(2026, 8, 12, 9, 0))

    def test_13_historical_day_settled_in_hr_attendance(self):
        """After finalization the previous day is a settled hr.attendance row."""
        self._log("h-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("h-out", self.emp_a, 2026, 8, 12, 18, 0)
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.finalization_date, self.day)
        # The dashboard reads past days from hr.attendance first — this row is
        # exactly what get_cell_detail / _cell_detail_from_attendance serves.
        self.assertTrue(att.check_out)

    def test_14_today_stays_live(self):
        """Finalizing 12 Aug does not create/modify a 13 Aug (live) record."""
        self._log("t-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("t-out", self.emp_a, 2026, 8, 12, 18, 0)
        # A live (today) punch that must be left untouched.
        live = self.env["hr.attendance"].create({
            "employee_id": self.emp_a.id,
            "check_in": self._utc(2026, 8, 13, 9, 0),
        })

        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)

        self.assertEqual(self.env["hr.attendance"].search_count(
            [("employee_id", "=", self.emp_a.id),
             ("finalization_date", "=", False),
             ("id", "=", live.id)]), 1)

    def test_15_redis_unavailable_historical_works(self):
        """Finalization (and its resulting settled data) does not depend on Redis."""
        redis_svc = self.env["attendance.redis.service"]
        original = type(redis_svc).publish_update

        def boom(self_):
            raise RuntimeError("Redis down")

        type(redis_svc).publish_update = boom
        try:
            self._log("rd-in", self.emp_a, 2026, 8, 12, 9, 0)
            self._log("rd-out", self.emp_a, 2026, 8, 12, 18, 0)
            result = self.svc.finalize_date(self.company, local_date=self.day, now=self.now)
        finally:
            type(redis_svc).publish_update = original

        self.assertEqual(result["status"], "success")
        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)  # persisted in PostgreSQL regardless

    def test_16_settlement_never_shrinks_approved_manual_times(self):
        """An approved manual request's widened times survive settlement.

        The manual-approval path merges earliest-in / latest-out into the
        day's record.  When the nightly job (or a live reconciliation) later
        re-derives the day from the raw punches, it must merge the same way —
        never shrink 9:41–18:45 back to the 10:05–13:27 punch extremes.
        """
        self._log("mn-in", self.emp_a, 2026, 8, 12, 10, 5)
        self._log("mn-out", self.emp_a, 2026, 8, 12, 13, 27)
        # What ManualAttendanceRequest._create_or_update_attendance leaves:
        # the day widened to the approved manual times.
        self.env["hr.attendance"].create({
            "employee_id": self.emp_a.id,
            "check_in": self._utc(2026, 8, 12, 9, 41),
            "check_out": self._utc(2026, 8, 12, 18, 45),
        })

        result = self.svc.finalize_date(
            self.company, local_date=self.day, now=self.now)
        self.assertEqual(result["status"], "success")

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.finalization_date, self.day)
        self.assertEqual(att.check_in, self._utc(2026, 8, 12, 9, 41))
        self.assertEqual(att.check_out, self._utc(2026, 8, 12, 18, 45))

        # Idempotent — a re-run keeps the merged (widened) times.
        self.svc.finalize_date(self.company, local_date=self.day, now=self.now)
        att2 = self._day_attendance(self.emp_a)
        self.assertEqual(len(att2), 1)
        self.assertEqual(att2.check_in, self._utc(2026, 8, 12, 9, 41))
        self.assertEqual(att2.check_out, self._utc(2026, 8, 12, 18, 45))
