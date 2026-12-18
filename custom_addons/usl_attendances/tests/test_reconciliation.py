"""Phase 6D-B — common attendance reconciliation layer.

Guarantees under test:

  - ``attendance.reconciliation`` is the single reusable bridge from
    ``attendance.device.log`` (``source == "middleware_api"``) to settled
    ``hr.attendance``.
  - The full chain works end-to-end: replay event → device.log →
    reconciliation → hr.attendance (check_in / check_out / finalization_date).
  - The calculation engine's output on the settled record is consistent.
  - Reconciliation is idempotent (a second run creates no duplicate record).
  - The break derivation was removed: intermediate punches never produce
    break minutes (IN/x/x/OUT → break 0, full span worked).
  - Unknown PINs are never mapped to a random employee.
  - A missing check-out is never fabricated.
  - An existing live/provisional record is promoted, not duplicated.
"""

from datetime import date, datetime, time, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_reconciliation")
class TestAttendanceReconciliation(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Isolate from pre-existing rows in the shared test DB.
        cls.env["hr.attendance"].sudo().search([]).unlink()
        cls.env["attendance.device.log"].sudo().search([]).unlink()

        cls.company = cls.env.ref("base.main_company")

        # Dhaka calendar (09:00–18:00) drives the engine's timezone and
        # scheduled hours.
        cls.calendar = cls.env["resource.calendar"].create({
            "name": "BD Reconciliation Calendar (09:00-18:00)",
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
            "name": "Reconciliation Emp A", "barcode": "997001",
            "company_id": cls.company.id,
        })
        cls.emp_b = cls.env["hr.employee"].create({
            "name": "Reconciliation Emp B", "barcode": "997002",
            "company_id": cls.company.id,
        })

        cls.recon = cls.env["attendance.reconciliation"]
        cls.sync = cls.env["attendance.sync.service"]
        cls.day = date(2026, 8, 12)  # historical local date

    # ── Helpers ───────────────────────────────────────────────────────────

    def _utc(self, y, m, d, hh, mm):
        """Naive UTC datetime from an Asia/Dhaka wall-clock time."""
        local = pytz_timezone("Asia/Dhaka").localize(datetime(y, m, d, hh, mm))
        return local.astimezone(pytz_utc).replace(tzinfo=None)

    def _window(self, local_date=None):
        """Naive-UTC ``(start, end)`` spanning the Asia/Dhaka day *local_date*."""
        local_date = local_date or self.day
        tz = pytz_timezone("Asia/Dhaka")
        start = tz.localize(
            datetime.combine(local_date, time.min)).astimezone(pytz_utc).replace(tzinfo=None)
        end = tz.localize(
            datetime.combine(local_date + timedelta(days=1), time.min)
        ).astimezone(pytz_utc).replace(tzinfo=None)
        return start, end

    def _log(self, tx, emp, y, m, d, hh, mm):
        """Create a middleware_api device log (untyped ``check_in``)."""
        return self.env["attendance.device.log"].create({
            "transaction_id": tx,
            "device_id": "DEV-RECON",
            "employee_code": emp.barcode,
            "employee_id": emp.id,
            "punch_time": self._utc(y, m, d, hh, mm),
            "punch_type": "check_in",
            "source": "middleware_api",
        })

    def _replay_event(self, event_id, pin, event_time):
        """Build a middleware replay event whose ``event_time`` is an ISO UTC string."""
        return {
            "event_id": event_id,
            "pin": pin,
            "name": "Replay Emp",
            "last_name": "",
            "area": "STBL-HQ",
            "event_time": event_time,
            "event_name": "Normal Verify Open",
            "event_point": "10.11.0.233-1",
            "reader_name": "10.11.0.233-1-Out",
            "device_name": "Ground Floor",
            "device_sn": "DEV-RECON",
            "verify_mode": "Face",
            "raw_response": "{}",
        }

    def _day_attendance(self, emp, local_date=None):
        return self.env["hr.attendance"].search([
            ("employee_id", "=", emp.id),
            ("finalization_date", "=", local_date or self.day),
        ])

    # ══════════════════════════════════════════════════════════════════════
    # End-to-end: replay → device.log → reconciliation → hr.attendance
    # ══════════════════════════════════════════════════════════════════════

    def test_01_end_to_end_replay_to_reconciliation(self):
        """Replay events land in device.log, then reconcile into one settled
        hr.attendance record with correct IN/OUT/finalization_date."""
        # 09:00 and 18:00 Dhaka = 03:00 and 12:00 UTC on 12 Aug.
        in_res = self.sync.ingest_replay_event(
            self._replay_event(4001, "997001", "2026-08-12T03:00:00+00:00"))
        out_res = self.sync.ingest_replay_event(
            self._replay_event(4002, "997001", "2026-08-12T12:00:00+00:00"))
        self.assertEqual(in_res["status"], "stored")
        self.assertEqual(out_res["status"], "stored")

        # 1. device.log rows exist with correct employee mapping.
        logs = self.env["attendance.device.log"].search([
            ("event_id", "in", [4001, 4002]),
        ])
        self.assertEqual(len(logs), 2)
        self.assertEqual(logs.mapped("employee_id"), self.emp_a)

        # 2. reconciliation finds the employee and settles one record.
        start, end = self._window()
        rec = self.recon.reconcile_employee_day(
            self.emp_a, self.day, start, end)

        self.assertTrue(rec)
        # 3. check_in / check_out are correct.
        self.assertEqual(rec.check_in, self._utc(2026, 8, 12, 9, 0))
        self.assertEqual(rec.check_out, self._utc(2026, 8, 12, 18, 0))
        # 4. finalization_date is the local historical date.
        self.assertEqual(rec.finalization_date, self.day)
        # 5. the calculation engine is consistent with the settled record.
        self.assertEqual(rec.worked_hours, 9.0)
        self.assertEqual(rec.break_minutes, 0)

        # 6. running reconciliation twice does not create duplicates.
        self.recon.reconcile_employee_day(self.emp_a, self.day, start, end)
        self.assertEqual(len(self._day_attendance(self.emp_a)), 1)

    # ══════════════════════════════════════════════════════════════════════
    # Break derivation removed
    # ══════════════════════════════════════════════════════════════════════

    def test_02_multi_punch_break_heuristic(self):
        """IN/x/x/OUT (untyped) → break 0 (derivation removed), 9h worked."""
        self._log("r-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("r-b1", self.emp_a, 2026, 8, 12, 13, 0)
        self._log("r-b2", self.emp_a, 2026, 8, 12, 14, 0)
        self._log("r-out", self.emp_a, 2026, 8, 12, 18, 0)

        start, end = self._window()
        self.recon.reconcile_employee_day(self.emp_a, self.day, start, end)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.break_minutes, 0)
        self.assertEqual(att.worked_hours, 9.0)

    # ══════════════════════════════════════════════════════════════════════
    # Whole-date reconciliation
    # ══════════════════════════════════════════════════════════════════════

    def test_03_reconcile_date_all_employees(self):
        """reconcile_date settles one record per employee and reports a summary."""
        self._log("a-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("a-out", self.emp_a, 2026, 8, 12, 18, 0)
        self._log("b-in", self.emp_b, 2026, 8, 12, 9, 0)
        self._log("b-out", self.emp_b, 2026, 8, 12, 18, 0)

        start, end = self._window()
        result = self.recon.reconcile_date(self.day, start, end)

        self.assertEqual(result["raw_events_total"], 4)
        self.assertEqual(result["raw_events_processed"], 4)
        self.assertEqual(result["employees_processed"], 2)
        self.assertEqual(result["successful_records"], 2)
        self.assertEqual(result["failed_records"], 0)
        self.assertEqual(result["unmatched_events"], 0)

        self.assertEqual(len(self._day_attendance(self.emp_a)), 1)
        self.assertEqual(len(self._day_attendance(self.emp_b)), 1)

    def test_04_unknown_pin_never_mapped(self):
        """An event with no employee_id is reported unmatched, not settled."""
        self.env["attendance.device.log"].create({
            "transaction_id": "unknown-recon",
            "device_id": "DEV-RECON",
            "employee_code": "999999",
            "employee_id": False,
            "punch_time": self._utc(2026, 8, 12, 9, 0),
            "punch_type": "check_in",
            "source": "middleware_api",
        })

        start, end = self._window()
        result = self.recon.reconcile_date(self.day, start, end)

        self.assertEqual(result["unmatched_events"], 1)
        self.assertEqual(result["successful_records"], 0)
        self.assertEqual(self.env["hr.attendance"].search_count([]), 0)

    # ══════════════════════════════════════════════════════════════════════
    # Settlement semantics preserved
    # ══════════════════════════════════════════════════════════════════════

    def test_05_missing_checkout_not_fabricated(self):
        """A lone punch → open record, no invented check_out."""
        self._log("o-in", self.emp_a, 2026, 8, 12, 9, 0)

        start, end = self._window()
        self.recon.reconcile_employee_day(self.emp_a, self.day, start, end)

        att = self._day_attendance(self.emp_a)
        self.assertEqual(len(att), 1)
        self.assertEqual(att.check_in, self._utc(2026, 8, 12, 9, 0))
        self.assertFalse(att.check_out)
        self.assertEqual(att.attendance_status, "missing_checkout")

    def test_06_promotes_existing_live_record(self):
        """A live provisional record for the day is promoted, not duplicated."""
        live = self.env["hr.attendance"].create({
            "employee_id": self.emp_a.id,
            "check_in": self._utc(2026, 8, 12, 9, 0),
        })
        self.assertFalse(live.finalization_date)

        self._log("p-in", self.emp_a, 2026, 8, 12, 9, 0)
        self._log("p-out", self.emp_a, 2026, 8, 12, 18, 0)

        start, end = self._window()
        rec = self.recon.reconcile_employee_day(self.emp_a, self.day, start, end)

        # The same record is promoted, not a new one created.
        self.assertEqual(rec.id, live.id)
        self.assertEqual(rec.finalization_date, self.day)
        self.assertEqual(rec.check_out, self._utc(2026, 8, 12, 18, 0))
        self.assertEqual(len(self._day_attendance(self.emp_a)), 1)
