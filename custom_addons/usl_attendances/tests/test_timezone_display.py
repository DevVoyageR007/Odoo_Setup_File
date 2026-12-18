"""Phase 6F — Bangladesh timezone / attendance datetime fix.

Covers the two guarantees of the timezone hardening:

1. **Canonical storage stays naive UTC** — middleware replay events, raw
   device logs, and ``hr.attendance`` never store Bangladesh-local wall-clock
   time.  The middleware's ``+06:00``/``+00:00`` strings are normalised to
   naive UTC at the ingestion boundary, and no ``+ timedelta(hours=6)`` is ever
   applied to a stored datetime.

2. **Display/business-day boundaries use the company timezone** — the dashboard
   (recent activity, live cell detail, finalized cell detail) converts naive
   UTC punches to the company ``Asia/Dhaka`` clock before emitting the
   ``time``/``time_display`` strings, and the live/finalized query windows span
   the company-local calendar day, not a naive UTC ``::date = …``.

The reference event is the user-reported case: a punch stored as
``2026-08-17 04:01:13`` (naive UTC) must render ``"10:01 AM"`` — the
``Asia/Dhaka`` wall clock — not ``"4:01 AM"``.
"""

from datetime import date, datetime, time, timedelta

from pytz import timezone as pytz_timezone, utc as pytz_utc

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_timezone_display")
class TestTimezoneDisplay(common.TransactionCase):

    # The exact instant from the user report, as naive UTC.
    PUNCH_UTC = datetime(2026, 8, 17, 4, 1, 13)

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # Isolate this suite from pre-existing rows in a shared test DB.
        cls.env["hr.attendance"].sudo().search([]).unlink()
        cls.env["attendance.device.log"].sudo().search([]).unlink()

        cls.company = cls.env.ref("base.main_company")
        cls.sync = cls.env["attendance.sync.service"]
        cls.engine = cls.env["attendance.calculation.engine"]
        cls.dashboard = cls.env["hr.attendance.dashboard"]

        # Dhaka calendar (09:30–18:30, Sun–Thu) on the main company.
        cls.calendar = cls.env["resource.calendar"].create({
            "name": "BD TZ Display Calendar (09:30-18:30)",
            "company_id": cls.company.id,
            "tz": "Asia/Dhaka",
            "hours_per_day": 9.0,
        })
        for dayofweek in ("0", "1", "2", "3", "6"):  # Mon–Thu + Sun
            cls.env["resource.calendar.attendance"].create({
                "name": "BD Work",
                "calendar_id": cls.calendar.id,
                "dayofweek": dayofweek,
                "hour_from": 9.5,
                "hour_to": 18.5,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar.id

        cls.emp = cls.env["hr.employee"].create({
            "name": "TZ Employee", "barcode": "880017",
            "company_id": cls.company.id,
        })

    # ── helpers ──────────────────────────────────────────────────────────

    def _utc(self, y, m, d, hh, mm, ss=0):
        """Naive UTC datetime from a local Dhaka wall-clock time."""
        local_tz = pytz_timezone("Asia/Dhaka")
        local_dt = local_tz.localize(datetime(y, m, d, hh, mm, ss))
        return local_dt.astimezone(pytz_utc).replace(tzinfo=None)

    def _log(self, tx, punch_time, employee=None, punch_type="check_in"):
        return self.env["attendance.device.log"].create({
            "transaction_id": tx,
            "device_id": "DEV-TZ",
            "employee_code": employee.barcode if employee else self.emp.barcode,
            "employee_id": employee.id if employee else self.emp.id,
            "punch_time": punch_time,
            "punch_type": punch_type,
            "source": "middleware_api",
            "received_at": datetime(2026, 8, 17, 4, 1, 20),
        })

    # ══════════════════════════════════════════════════════════════════════
    # TEST 1 — middleware replay datetime → naive UTC (no double conversion)
    # ══════════════════════════════════════════════════════════════════════

    def test_01_replay_dt_to_utc(self):
        # Aware UTC string (what publisher.py emits) → naive UTC.
        self.assertEqual(
            self.sync._replay_dt_to_utc("2026-08-17T04:01:13+00:00"),
            datetime(2026, 8, 17, 4, 1, 13),
        )
        # Aware +06:00 string (BD wall clock) → correctly normalised to naive UTC,
        # NOT stored as BD-local time.
        self.assertEqual(
            self.sync._replay_dt_to_utc("2026-08-17T10:01:13+06:00"),
            datetime(2026, 8, 17, 4, 1, 13),
        )
        # Naive input is treated as already-UTC (no silent +6h shift).
        self.assertEqual(
            self.sync._replay_dt_to_utc("2026-08-17 04:01:13"),
            datetime(2026, 8, 17, 4, 1, 13),
        )
        # Invalid / empty → None (fail-safe, never fabricates a time).
        self.assertIsNone(self.sync._replay_dt_to_utc("not-a-time"))
        self.assertIsNone(self.sync._replay_dt_to_utc(""))

    # ══════════════════════════════════════════════════════════════════════
    # TEST 2 — timezone resolution prefers the company calendar
    # ══════════════════════════════════════════════════════════════════════

    def test_02_resolve_timezone_company_calendar(self):
        tz = self.engine._resolve_timezone(self.emp)
        self.assertEqual(tz.zone, "Asia/Dhaka")

    # ══════════════════════════════════════════════════════════════════════
    # TEST 3 — engine _utc_to_local converts the reference instant
    # ══════════════════════════════════════════════════════════════════════

    def test_03_utc_to_local_reference_instant(self):
        local = self.engine._utc_to_local(self.PUNCH_UTC, self.emp)
        self.assertEqual(local.strftime("%H:%M:%S"), "10:01:13")
        self.assertEqual(local.date(), date(2026, 8, 17))

    # ══════════════════════════════════════════════════════════════════════
    # TEST 4 — dashboard company timezone + NULL-employee localisation
    # ══════════════════════════════════════════════════════════════════════

    def test_04_company_timezone_and_null_employee_punch(self):
        self.assertEqual(self.dashboard._company_timezone().zone, "Asia/Dhaka")
        # A device log with no resolved employee must still use the company tz.
        local = self.dashboard._punch_local(self.PUNCH_UTC, None)
        self.assertEqual(local.strftime("%H:%M:%S"), "10:01:13")

    # ══════════════════════════════════════════════════════════════════════
    # TEST 5 — punch time strings: local wall clock + absolute-UTC timestamp
    # ══════════════════════════════════════════════════════════════════════

    def test_05_punch_time_strings(self):
        ts, time_s, time_display, local_date = self.dashboard._punch_time_strings(
            self.PUNCH_UTC, self.emp)
        self.assertEqual(ts, "2026-08-17T04:01:13+00:00")   # JS absolute instant
        self.assertEqual(time_s, "10:01:13")                 # Dhaka wall clock
        self.assertEqual(time_display, "10:01 AM")
        self.assertEqual(local_date, "2026-08-17")
        # Empty input → empty strings, never a crash.
        self.assertEqual(self.dashboard._punch_time_strings(None), ("", "", "", ""))

    # ══════════════════════════════════════════════════════════════════════
    # TEST 6 — live cell detail (device log) renders Dhaka wall clock
    # ══════════════════════════════════════════════════════════════════════

    def test_06_cell_detail_device_log_localized(self):
        self._log("tz-live-1", self.PUNCH_UTC)
        d = datetime(2026, 8, 17)
        records = self.dashboard._cell_detail_from_device_log(
            self.emp.id, d, d + timedelta(days=1))
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["time"], "10:01:13")
        self.assertEqual(records[0]["time_display"], "10:01 AM")
        self.assertEqual(records[0]["timestamp"], "2026-08-17T04:01:13+00:00")
        self.assertEqual(records[0]["store"], "device_log")

    # ══════════════════════════════════════════════════════════════════════
    # TEST 7 — finalized cell detail (hr.attendance) renders Dhaka wall clock
    # ══════════════════════════════════════════════════════════════════════

    def test_07_cell_detail_attendance_localized(self):
        att = self.env["hr.attendance"].create({
            "employee_id": self.emp.id,
            "check_in": self.PUNCH_UTC,
            "check_out": self._utc(2026, 8, 17, 18, 0),
        })
        d = datetime(2026, 8, 17)
        records = self.dashboard._cell_detail_from_attendance(
            self.emp.id, d, d + timedelta(days=1), "2026-08-17")
        self.assertEqual(len(records), 2)  # one check_in + one check_out
        check_in = [r for r in records if r["punch_type"] == "check_in"][0]
        self.assertEqual(check_in["time"], "10:01:13")
        self.assertEqual(check_in["time_display"], "10:01 AM")
        self.assertEqual(check_in["timestamp"], "2026-08-17T04:01:13+00:00")

    # ══════════════════════════════════════════════════════════════════════
    # TEST 8 — recent activity feed renders Dhaka wall clock
    # ══════════════════════════════════════════════════════════════════════

    def test_08_recent_activity_localized(self):
        self._log("tz-recent-1", self.PUNCH_UTC)
        records = self.dashboard.get_recent_activity(20)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["time"], "10:01:13")
        self.assertEqual(records[0]["time_display"], "10:01 AM")
        self.assertEqual(records[0]["timestamp"], "2026-08-17T04:01:13+00:00")
        self.assertEqual(records[0]["date"], "2026-08-17")
        self.assertEqual(records[0]["created_at"], "2026-08-17T04:01:20+00:00")

    # ══════════════════════════════════════════════════════════════════════
    # TEST 9 — company-local day window spans the Dhaka midnight boundary
    # ══════════════════════════════════════════════════════════════════════

    def test_09_local_day_utc_window(self):
        start_utc, end_utc = self.dashboard._local_day_utc_window(date(2026, 8, 17))
        # 2026-08-17 00:00 Dhaka = 2026-08-16 18:00 UTC.
        self.assertEqual(start_utc, datetime(2026, 8, 16, 18, 0, 0))
        # 2026-08-18 00:00 Dhaka = 2026-08-17 18:00 UTC.
        self.assertEqual(end_utc, datetime(2026, 8, 17, 18, 0, 0))

        # A punch at 23:59 Dhaka (17:59 UTC) belongs to 17 Aug; one at
        # 00:00 Dhaka next day (18:00 UTC) does not.
        self._log("tz-window-in", datetime(2026, 8, 17, 17, 59, 0))
        self._log("tz-window-out", datetime(2026, 8, 17, 18, 0, 0))
        d = datetime(2026, 8, 17)
        records = self.dashboard._cell_detail_from_device_log(
            self.emp.id, d, d + timedelta(days=1))
        self.assertEqual([r["transaction_id"] for r in records], ["tz-window-in"])

    # ══════════════════════════════════════════════════════════════════════
    # TEST 10 — storage integrity: naive UTC stored, engine reads Dhaka clock
    # ══════════════════════════════════════════════════════════════════════

    def test_10_storage_stays_utc_engine_reads_dhaka(self):
        # The stored device-log punch is EXACTLY the naive UTC instant — no +6h.
        log = self._log("tz-store-1", self.PUNCH_UTC)
        self.assertEqual(log.punch_time, datetime(2026, 8, 17, 4, 1, 13))

        # The engine treats that stored UTC value as 10:01:13 Dhaka: 31 minutes
        # late against the 09:30 scheduled start.  This proves storage is UTC and
        # the conversion happens once, in the engine (never a +6h storage shift).
        r = self.engine._compute_raw(
            self.PUNCH_UTC, self._utc(2026, 8, 17, 18, 30), self.emp)
        self.assertEqual(r["late_minutes"], 31)
        self.assertEqual(r["check_in_local"].strftime("%H:%M:%S"), "10:01:13")
