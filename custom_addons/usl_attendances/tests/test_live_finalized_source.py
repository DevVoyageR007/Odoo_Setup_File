"""Dashboard day-detail source merging (live + finalized, device + manual).

Guarantees under test:

  - ``hr.attendance.dashboard`` classifies the current company-calendar day
    as *live* and every past day as *finalized* (the matrix still uses this
    to pick its data path).
  - ``get_cell_detail`` MERGES the stores on every date: raw
    ``attendance.device.log`` punches keep their verification method
    (fingerprint / face / card) and device even after the nightly
    finalization cron — a finalized day renders exactly like the live day.
  - ``hr.attendance`` check-in/out times NOT covered by a device punch
    (an approved Manual Attendance Request) are appended as MANUAL rows on
    every date — live days included.
  - A day with data in neither store falls back to the mock API.
"""

from datetime import datetime, timedelta

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_live_finalized")
class TestLiveFinalizedSource(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.dashboard = cls.env["hr.attendance.dashboard"]
        cls.emp = cls.env["hr.employee"].create({
            "name": "Source Switch Employee", "barcode": "991001",
        })
        cls.today = cls.dashboard._company_today()
        cls.yesterday = cls.today - timedelta(days=1)

        def _dt(day, hour, minute):
            return datetime.combine(day, datetime.min.time()).replace(
                hour=hour, minute=minute)

        # ── Yesterday: raw device punches AND a finalized hr.attendance ──
        cls.env["attendance.device.log"].create({
            "transaction_id": "tx-y-in", "device_id": "DEV-1",
            "employee_code": "991001", "employee_id": cls.emp.id,
            "punch_time": _dt(cls.yesterday, 9, 5),
            "punch_type": "check_in", "source": "api_pull",
        })
        cls.env["attendance.device.log"].create({
            "transaction_id": "tx-y-out", "device_id": "DEV-1",
            "employee_code": "991001", "employee_id": cls.emp.id,
            "punch_time": _dt(cls.yesterday, 17, 50),
            "punch_type": "check_out", "source": "api_pull",
        })
        cls.env["hr.attendance"].create({
            "employee_id": cls.emp.id,
            "check_in": _dt(cls.yesterday, 9, 5),
            "check_out": _dt(cls.yesterday, 18, 0),
        })

        # ── Today: a raw device punch + a live (open) hr.attendance ─────
        cls.env["attendance.device.log"].create({
            "transaction_id": "tx-t-in", "device_id": "DEV-1",
            "employee_code": "991001", "employee_id": cls.emp.id,
            "punch_time": _dt(cls.today, 9, 2),
            "punch_type": "check_in", "source": "api_pull",
        })
        cls.env["hr.attendance"].create({
            "employee_id": cls.emp.id,
            "check_in": _dt(cls.today, 9, 2),
        })

    def test_01_live_finalized_date_classification(self):
        self.assertTrue(self.dashboard._is_live_date(self.today))
        self.assertFalse(self.dashboard._is_live_date(self.yesterday))
        self.assertEqual(
            self.dashboard._data_source_for_date(self.today), "live",
        )
        self.assertEqual(
            self.dashboard._data_source_for_date(self.yesterday), "finalized",
        )

    def test_02_past_date_merges_device_punches_with_manual_times(self):
        records = self.dashboard.get_cell_detail(self.emp.id, str(self.yesterday))
        self.assertTrue(records)
        # The raw device punches survive finalization (9:05 in, 17:50 out)…
        self.assertEqual(
            {r["transaction_id"] for r in records if r["store"] == "device_log"},
            {"tx-y-in", "tx-y-out"},
        )
        # …and only the settled time with NO device punch behind it
        # (the 18:00 check-out) is emitted as a MANUAL row.  The 9:05
        # check-in matches the raw punch exactly and must NOT be
        # double-rendered as manual.
        manual_rows = [r for r in records if r["store"] == "attendance"]
        self.assertEqual(len(manual_rows), 1)
        self.assertEqual(manual_rows[0]["punch_type"], "check_out")
        self.assertEqual(manual_rows[0]["verification_type"], "manual")
        self.assertEqual(manual_rows[0]["device_name"], "Manual / API")
        # Merged rows are chronological.
        timestamps = [r["timestamp"] for r in records]
        self.assertEqual(timestamps, sorted(timestamps))

    def test_03_today_serves_live_device_log(self):
        records = self.dashboard.get_cell_detail(self.emp.id, str(self.today))
        self.assertTrue(records)
        self.assertEqual({r["store"] for r in records}, {"device_log"})
        # The raw live transaction id is surfaced, not the day record.
        self.assertTrue(any(r["transaction_id"] == "tx-t-in" for r in records))

    def test_04_past_with_only_device_log_falls_back_to_audit(self):
        day_before = self.today - timedelta(days=2)
        self.env["attendance.device.log"].create({
            "transaction_id": "tx-old-in", "device_id": "DEV-1",
            "employee_code": "991001", "employee_id": self.emp.id,
            "punch_time": datetime.combine(
                day_before, datetime.min.time()).replace(hour=9, minute=0),
            "punch_type": "check_in", "source": "api_pull",
        })
        records = self.dashboard.get_cell_detail(self.emp.id, str(day_before))
        self.assertTrue(records)
        self.assertTrue(any(r["transaction_id"] == "tx-old-in" for r in records))
        self.assertEqual({r["store"] for r in records}, {"device_log"})

    def test_05_past_with_no_data_returns_empty(self):
        empty_day = self.today - timedelta(days=30)
        self.assertEqual(
            self.dashboard.get_cell_detail(self.emp.id, str(empty_day)), [],
        )

    # ── Regression: approved manual attendance visible on a LIVE day ────
    # (the day detail used to show ONLY the ZKTeco punches on today.)

    def test_06_live_day_shows_manual_entry_alongside_device_punches(self):
        # An approved manual request for TODAY (well outside the device
        # punch times) settles as 8:30–18:30 on the day engine.
        self.env["hr.attendance"].create({
            "employee_id": self.emp.id,
            "check_in": datetime.combine(
                self.today, datetime.min.time()).replace(hour=8, minute=30),
            "check_out": datetime.combine(
                self.today, datetime.min.time()).replace(hour=18, minute=30),
        })
        records = self.dashboard.get_cell_detail(self.emp.id, str(self.today))
        self.assertTrue(records)
        stores = {r["store"] for r in records}
        self.assertEqual(stores, {"device_log", "attendance"})
        # The ZKTeco punch is still there with its own identity…
        device_rows = [r for r in records if r["store"] == "device_log"]
        self.assertTrue(any(r["transaction_id"] == "tx-t-in"
                            for r in device_rows))
        # …and BOTH manual times are now visible in the day detail.
        manual_rows = [r for r in records if r["store"] == "attendance"]
        self.assertEqual(
            {r["punch_type"] for r in manual_rows}, {"check_in", "check_out"})
        self.assertTrue(all(r["verification_type"] == "manual"
                            for r in manual_rows))

    # ── Regression: finalized day keeps the device identity ─────────────
    # (after the nightly 03:00 cron the day detail used to relabel every
    # punch as MANUAL instead of keeping fingerprint / face badges.)

    def test_07_finalized_day_renders_like_the_live_day(self):
        emp2 = self.env["hr.employee"].create({
            "name": "Settled Device Employee", "barcode": "991002",
        })
        # A pure device day: the settled record copies the first/last
        # punch timestamps exactly — what finalize_date produces.
        for tx, hour, vtype in (("tx-s-in", 9, "fingerprint"),
                                ("tx-s-out", 17, "face")):
            self.env["attendance.device.log"].create({
                "transaction_id": tx, "device_id": "DEV-2",
                "employee_code": "991002", "employee_id": emp2.id,
                "punch_time": datetime.combine(
                    self.yesterday, datetime.min.time()).replace(hour=hour),
                "punch_type": "check_in" if tx.endswith("in") else "check_out",
                "verification_type": vtype,
                "source": "middleware_api",
            })
        self.env["hr.attendance"].create({
            "employee_id": emp2.id,
            "check_in": datetime.combine(
                self.yesterday, datetime.min.time()).replace(hour=9),
            "check_out": datetime.combine(
                self.yesterday, datetime.min.time()).replace(hour=17),
        })
        records = self.dashboard.get_cell_detail(emp2.id, str(self.yesterday))
        self.assertTrue(records)
        # Settled times are fully covered by the raw punches — the day
        # detail must render ONLY the device rows, badges intact.
        self.assertEqual({r["store"] for r in records}, {"device_log"})
        self.assertEqual([r["verification_type"] for r in records],
                         ["fingerprint", "face"])
        self.assertEqual([r["device_id"] for r in records], ["DEV-2", "DEV-2"])

    def test_08_manual_only_day_stays_manual(self):
        # No device punches at all — a genuinely manual day (e.g. a missed
        # punch) keeps rendering as two MANUAL rows.
        emp3 = self.env["hr.employee"].create({
            "name": "Manual Only Employee", "barcode": "991003",
        })
        self.env["hr.attendance"].create({
            "employee_id": emp3.id,
            "check_in": datetime.combine(
                self.yesterday, datetime.min.time()).replace(hour=9, minute=41),
            "check_out": datetime.combine(
                self.yesterday, datetime.min.time()).replace(hour=18, minute=45),
        })
        records = self.dashboard.get_cell_detail(emp3.id, str(self.yesterday))
        self.assertEqual(len(records), 2)
        self.assertEqual({r["store"] for r in records}, {"attendance"})
        self.assertTrue(all(r["verification_type"] == "manual"
                            for r in records))
        self.assertEqual([r["punch_type"] for r in records],
                         ["check_in", "check_out"])
