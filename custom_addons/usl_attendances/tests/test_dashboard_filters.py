"""Attendance Dashboard — functional filter suite.

Guarantees under test (all data created through the ORM — no database
ids, no static fixture records):

  - Department / Job Position / Job Title / Employee filters narrow the
    matrix AND the KPI cards from the same filtered dataset.
  - Month / Year filtering (and their combination) works.
  - Every legitimate status filters correctly (present, late, early_out,
    late_early, missing_checkout, absent, leave) — ``half_day`` is gone
    (classification removed; short days derive early_out).
  - A validated leave cell carries its Time Off Type — ``leave_code`` /
    ``leave_name`` read live from ``hr.leave.type`` (new types appear
    automatically), and the day detail explains the cell with a synthetic
    leave row.
  - Punch Type Face / Fingerprint / Manual map to real device-log data
    (``verification_type``) and to the manual-entry detection rule.
  - The Device dropdown is built dynamically from real punch data and
    configured ZKTeco devices — a device added later appears on its own.
  - Filters AND together; invalid parent/child combinations yield a clean
    empty result, never an error.
  - A non-HR user stays scoped to their own employee whatever filters
    they pass (self-service isolation is not weakened by the filters).
"""

from datetime import date, datetime, timedelta

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_dash_filters")
class TestDashboardFilters(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.company = cls.env.ref("base.main_company")

        # ── Deterministic calendar: Mon–Fri 08:00–17:00, UTC ───────────
        # The engine resolves timezone + schedule from the company
        # calendar, so statuses (late / early out / …) are deterministic.
        cls.calendar = cls.env["resource.calendar"].create({
            "name": "DashFilter 8-17 UTC",
            "company_id": cls.company.id,
            "tz": "UTC",
            "hours_per_day": 8.0,
        })
        # Odoo 19 ``default_get`` copies the COMPANY calendar's rows into
        # every new calendar — drop the copies so only our rows remain and
        # the engine's schedule is exactly what this suite defines.
        cls.calendar.attendance_ids.unlink()
        for dayofweek in ("0", "1", "2", "3", "4"):
            cls.env["resource.calendar.attendance"].create({
                "name": "DashFilter Work",
                "calendar_id": cls.calendar.id,
                "dayofweek": dayofweek,
                "hour_from": 8.0,
                "hour_to": 17.0,
                "day_period": "full_day",
            })
        cls.company.resource_calendar_id = cls.calendar.id

        # ── A guaranteed past working day (today, or the most recent
        #    weekday) so matrix cells can never land in the "future" ────
        cls.test_day = date.today()
        while cls.test_day.weekday() >= 5:
            cls.test_day -= timedelta(days=1)

        # ── Organisational records (ORM-created — no hardcoded ids) ────
        cls.dept_eng = cls.env["hr.department"].create(
            {"name": "DashFilter Engineering"})
        cls.dept_sales = cls.env["hr.department"].create(
            {"name": "DashFilter Sales"})
        cls.dept_empty = cls.env["hr.department"].create(
            {"name": "DashFilter Nowhere"})  # no employees — must not appear
        cls.job_dev = cls.env["hr.job"].create({"name": "DashFilter Developer"})
        cls.job_sales = cls.env["hr.job"].create({"name": "DashFilter Sales Rep"})

        def _emp(name, dept, job, title):
            return cls.env["hr.employee"].create({
                "name": name,
                "department_id": dept.id,
                "job_id": job.id,
                "job_title": title,
            })

        # alice: present, face punch on DEV-A
        cls.alice = _emp("DashF Alice", cls.dept_eng, cls.job_dev, "Backend Dev")
        # bob: late, fingerprint punch on DEV-B
        cls.bob = _emp("DashF Bob", cls.dept_eng, cls.job_dev, "Frontend Dev")
        # carol: missing checkout, NO device punch (pure manual entry)
        cls.carol = _emp("DashF Carol", cls.dept_sales, cls.job_sales,
                         "Account Manager")
        # dan: on leave the whole test day
        cls.dan = _emp("DashF Dan", cls.dept_sales, cls.job_sales,
                       "Account Manager")
        # eve: short day → early_out, face punch on DEV-A
        cls.eve = _emp("DashF Eve", cls.dept_eng, cls.job_dev, "Backend Dev")
        # fred: no attendance, no leave → absent
        cls.fred = _emp("DashF Fred", cls.dept_sales, cls.job_sales,
                        "Account Manager")

        Attendance = cls.env["hr.attendance"]
        d = cls.test_day

        # alice 08:00–17:00 → present
        Attendance.create({
            "employee_id": cls.alice.id,
            "check_in": datetime.combine(d, datetime.min.time()).replace(hour=8),
            "check_out": datetime.combine(d, datetime.min.time()).replace(hour=17),
        })
        # bob 10:00–17:00 → late (sched start 08:00)
        Attendance.create({
            "employee_id": cls.bob.id,
            "check_in": datetime.combine(d, datetime.min.time()).replace(hour=10),
            "check_out": datetime.combine(d, datetime.min.time()).replace(hour=17),
        })
        # carol 08:30– → missing checkout
        Attendance.create({
            "employee_id": cls.carol.id,
            "check_in": datetime.combine(d, datetime.min.time()).replace(hour=8, minute=30),
        })
        # eve 08:00–11:00 → early_out (short day; half_day removed)
        Attendance.create({
            "employee_id": cls.eve.id,
            "check_in": datetime.combine(d, datetime.min.time()).replace(hour=8),
            "check_out": datetime.combine(d, datetime.min.time()).replace(hour=11),
        })

        # dan: validated leave on the test day
        cls.leave_type = cls.env["hr.leave.type"].search([
            ("requires_allocation", "=", False),
            ("leave_validation_type", "!=", "no_validation"),
        ], limit=1)
        if not cls.leave_type:
            cls.leave_type = cls.env["hr.leave.type"].create({
                "name": "DashFilter Unpaid",
                "requires_allocation": False,
                "leave_validation_type": "hr",
                "request_unit": "day",
            })
        # A short code so the leave cell can be asserted end-to-end (the
        # code is what the matrix cell displays instead of the generic Lv).
        cls.leave_type.code = "DFL"
        cls.env["hr.leave"].with_context(
            leave_skip_state_check=True,
        ).create({
            "employee_id": cls.dan.id,
            "holiday_status_id": cls.leave_type.id,
            "request_date_from": d,
            "request_date_to": d,
            "state": "validate",
        })

        # ── Raw device punches (the real device source) ────────────────
        Log = cls.env["attendance.device.log"]

        def _punch(emp, hour, device_serial, device_label, verif, minute=0):
            Log.create({
                "transaction_id": f"dashf-{device_serial}-{emp.id}-{hour}{minute}",
                "device_id": device_serial,
                "device_name": device_label,
                "employee_id": emp.id,
                "punch_time": datetime.combine(
                    d, datetime.min.time()).replace(hour=hour, minute=minute),
                "punch_type": "check_in",
                "verification_type": verif,
                "sync_status": "processed",
                "source": "api_pull",
            })

        _punch(cls.alice, 8, "DASHF-DEV-A", "DashF Main Gate", "face")
        _punch(cls.bob, 10, "DASHF-DEV-B", "DashF Back Door", "fingerprint")
        _punch(cls.eve, 8, "DASHF-DEV-A", "DashF Main Gate", "face")
        # Device check-out punches: without them the check-out endpoint of
        # each settled attendance would itself count as a manual entry —
        # the same rule get_cell_detail applies when building day details.
        _punch(cls.alice, 17, "DASHF-DEV-A", "DashF Main Gate", "face")
        _punch(cls.bob, 17, "DASHF-DEV-B", "DashF Back Door", "fingerprint")
        _punch(cls.eve, 11, "DASHF-DEV-A", "DashF Main Gate", "face")

        cls.dash_model = cls.env["hr.attendance.dashboard"]

    # ── Helpers ───────────────────────────────────────────────────────────

    def _dash(self, **filters):
        filters.setdefault("month", self.test_day.month)
        filters.setdefault("year", self.test_day.year)
        return self.dash_model.get_dashboard_data(period="this_month", **filters)

    def _names(self, res):
        return [e["name"] for e in res["matrix"]["employees"]]

    def _cell(self, res, emp_name):
        for e in res["matrix"]["employees"]:
            if e["name"] == emp_name:
                return e["daily_status"].get(self.test_day.day, {})
        return {}

    def _option_ids(self, res, key):
        return [o["id"] for o in res["filters"][key]]

    # ── 1–4: organisational filters ───────────────────────────────────────

    def test_01_department_filter(self):
        res = self._dash(department_id=self.dept_eng.id)
        self.assertEqual(
            sorted(self._names(res)),
            ["DashF Alice", "DashF Bob", "DashF Eve"],
        )
        self.assertEqual(res["kpi"]["total_employees"], 3)
        self.assertEqual(res["kpi"]["present_today"], 3)
        # Options cascade: only Engineering's jobs/employees remain.
        self.assertEqual(self._option_ids(res, "job_positions"),
                         [self.job_dev.id])
        self.assertNotIn(self.job_sales.id, self._option_ids(res, "job_positions"))

    def test_02_job_position_filter(self):
        res = self._dash(job_position_id=self.job_sales.id)
        self.assertEqual(
            sorted(self._names(res)),
            ["DashF Carol", "DashF Dan", "DashF Fred"],
        )
        self.assertEqual(res["kpi"]["total_employees"], 3)

    def test_03_job_title_filter(self):
        res = self._dash(job_title="Backend Dev")
        self.assertEqual(sorted(self._names(res)),
                         ["DashF Alice", "DashF Eve"])

    def test_04_employee_filter(self):
        res = self._dash(employee_id=self.bob.id)
        self.assertEqual(self._names(res), ["DashF Bob"])
        self.assertEqual(res["kpi"]["total_employees"], 1)
        # Employee options keep the full narrowed pool — selecting one
        # employee must not collapse the dropdown to that entry alone.
        # (The suite runs on a database with other employees, so count
        # only this suite's records, never absolute totals.)
        option_names = [o["name"] for o in res["filters"]["employees"]]
        dashf = [n for n in option_names if n.startswith("DashF ")]
        self.assertEqual(dashf, ["DashF Alice", "DashF Bob", "DashF Carol",
                                 "DashF Dan", "DashF Eve", "DashF Fred"])

    # ── 5–7: month / year ─────────────────────────────────────────────────

    def test_05_month_filter(self):
        other_month = (self.test_day.month % 12) + 1
        res = self._dash(department_id=self.dept_eng.id, month=other_month,
                         year=self.test_day.year + (1 if other_month == 1 else 0))
        self.assertEqual(res["kpi"]["present_today"], 0)
        self.assertEqual(res["kpi"]["total_hours_today"], 0.0)

    def test_06_year_filter(self):
        res = self._dash(department_id=self.dept_eng.id,
                         year=self.test_day.year + 1)
        self.assertEqual(res["kpi"]["present_today"], 0)

    def test_07_month_year_combination(self):
        res = self._dash(department_id=self.dept_eng.id)
        self.assertEqual(res["kpi"]["present_today"], 3)
        self.assertEqual(
            self._cell(res, "DashF Alice").get("status"), "present")

    # ── 8: statuses ───────────────────────────────────────────────────────

    def test_08_status_filters(self):
        # dept scopes each case to this suite's records only — the suite
        # runs on a database that already contains other employees.
        expected = {
            "present": ("DashF Alice", self.dept_eng),
            "late": ("DashF Bob", self.dept_eng),
            "early_out": ("DashF Eve", self.dept_eng),
            "missing_checkout": ("DashF Carol", self.dept_sales),
            "leave": ("DashF Dan", self.dept_sales),
            "absent": ("DashF Fred", self.dept_sales),
        }
        dept_members = {
            self.dept_eng: ["DashF Alice", "DashF Bob", "DashF Eve"],
            self.dept_sales: ["DashF Carol", "DashF Dan", "DashF Fred"],
        }
        for status, (emp_name, dept) in expected.items():
            res = self._dash(status=status, department_id=dept.id)
            cell = self._cell(res, emp_name)
            self.assertEqual(
                cell.get("status"), status,
                f"status={status}: expected {emp_name} cell to survive, got {cell}",
            )
            # Every OTHER in-department employee's day is blanked.
            for other in dept_members[dept]:
                if other != emp_name:
                    self.assertEqual(
                        self._cell(res, other).get("status"), "",
                        f"status={status}: {other} should be blanked",
                    )
            # The KPI cards reflect the same filtered dataset.  A leave or
            # absent day is not a worked day, so the present KPI stays 0.
            expected_present = 0 if status in ("leave", "absent") else 1
            self.assertEqual(res["kpi"]["present_today"], expected_present,
                             f"status={status}: KPI present must follow the filter")

    # ── 8b: leave cells carry their Time Off Type ────────────────────────

    def test_08b_leave_cell_shows_time_off_type(self):
        """A validated leave cell carries the type's code/name; the day
        detail explains it with a synthetic leave row."""
        res = self._dash()
        cell = self._cell(res, "DashF Dan")
        self.assertEqual(cell.get("status"), "leave")
        self.assertEqual(cell.get("leave_code"), "DFL")
        self.assertEqual(cell.get("leave_name"), self.leave_type.name)

        # The type rides along on the filtered view too (leave filter).
        filtered = self._dash(status="leave", department_id=self.dept_sales.id)
        fcell = self._cell(filtered, "DashF Dan")
        self.assertEqual(fcell.get("status"), "leave")
        self.assertEqual(fcell.get("leave_code"), "DFL")

        # Clicking the cell answers "which leave is this?".
        records = self.dash_model.get_cell_detail(
            self.dan.id, str(self.test_day))
        leave_rows = [r for r in records if r.get("store") == "hr_leave"]
        self.assertEqual(len(leave_rows), 1)
        self.assertEqual(leave_rows[0]["punch_type"], "leave")
        self.assertIn(self.leave_type.name, leave_rows[0]["notes"])

        # Other employees' days gain no leave row.
        alice_rows = self.dash_model.get_cell_detail(
            self.alice.id, str(self.test_day))
        self.assertFalse([r for r in alice_rows if r.get("store") == "hr_leave"])

    # ── 9–11: punch types ─────────────────────────────────────────────────

    def test_09_punch_type_face(self):
        res = self._dash(punch_type="face")
        self.assertEqual(self._cell(res, "DashF Alice").get("status"), "present")
        self.assertEqual(self._cell(res, "DashF Eve").get("status"), "early_out")
        # bob punched fingerprint, carol is manual → blanked
        self.assertEqual(self._cell(res, "DashF Bob").get("status"), "")
        self.assertEqual(self._cell(res, "DashF Carol").get("status"), "")

    def test_10_punch_type_fingerprint(self):
        res = self._dash(punch_type="fingerprint")
        self.assertEqual(self._cell(res, "DashF Bob").get("status"), "late")
        self.assertEqual(self._cell(res, "DashF Alice").get("status"), "")

    def test_11_punch_type_manual(self):
        res = self._dash(punch_type="manual")
        # carol's times have no device punch behind them → manual entry
        self.assertEqual(
            self._cell(res, "DashF Carol").get("status"), "missing_checkout")
        # alice/bob/eve times are covered by device punches → blanked
        for emp in ("DashF Alice", "DashF Bob", "DashF Eve"):
            self.assertEqual(self._cell(res, emp).get("status"), "")

    # ── 12, 19: dynamic devices ───────────────────────────────────────────

    def test_12_device_filter_and_dynamic_options(self):
        res = self._dash()
        devices = self._option_ids(res, "devices")
        self.assertIn("DASHF-DEV-A", devices)
        self.assertIn("DASHF-DEV-B", devices)

        res = self._dash(device_id="DASHF-DEV-A")
        self.assertEqual(self._cell(res, "DashF Alice").get("status"), "present")
        self.assertEqual(self._cell(res, "DashF Eve").get("status"), "early_out")
        # bob punched a different device → blanked
        self.assertEqual(self._cell(res, "DashF Bob").get("status"), "")

        # A device added later appears in the options with no code change.
        self.env["attendance.device.log"].create({
            "transaction_id": "dashf-late-device",
            "device_id": "DASHF-DEV-C",
            "device_name": "DashF Roof",
            "employee_id": self.alice.id,
            "punch_time": datetime.combine(
                self.test_day, datetime.min.time()).replace(hour=8),
            "punch_type": "check_in",
            "verification_type": "card",
            "sync_status": "processed",
        })
        res = self._dash()
        self.assertIn("DASHF-DEV-C", self._option_ids(res, "devices"))

    def test_13_device_options_include_zkteco_config(self):
        # Configured ZKTeco devices are offered even before their first punch.
        self.env["usl.zkteco.config"].create({
            "name": "DASHF-CONFIG-X",
            "device_ip": "10.0.0.123",
        })
        res = self._dash()
        self.assertIn("DASHF-CONFIG-X", self._option_ids(res, "devices"))

    # ── 13–15: combinations and cascading ─────────────────────────────────

    def test_14_department_plus_employee(self):
        res = self._dash(department_id=self.dept_eng.id,
                         employee_id=self.alice.id)
        self.assertEqual(self._names(res), ["DashF Alice"])

    def test_15_all_filters_combined(self):
        res = self._dash(
            department_id=self.dept_eng.id,
            job_position_id=self.job_dev.id,
            job_title="Backend Dev",
            employee_id=self.alice.id,
            status="present",
            punch_type="face",
            device_id="DASHF-DEV-A",
        )
        self.assertEqual(self._names(res), ["DashF Alice"])
        self.assertEqual(self._cell(res, "DashF Alice").get("status"), "present")
        self.assertEqual(res["kpi"]["present_today"], 1)
        # The same combination with ONE wrong filter drops the result.
        res = self._dash(
            department_id=self.dept_eng.id,
            job_position_id=self.job_dev.id,
            job_title="Backend Dev",
            employee_id=self.alice.id,
            status="late",  # alice was present, not late
        )
        self.assertEqual(res["kpi"]["present_today"], 0)
        self.assertEqual(self._cell(res, "DashF Alice").get("status"), "")

    def test_16_invalid_parent_child_combination(self):
        # job_sales exists only in Sales — combined with Engineering the
        # employee pool is empty: clean empty state, no error.
        res = self._dash(department_id=self.dept_eng.id,
                         job_position_id=self.job_sales.id)
        self.assertEqual(res["matrix"]["employees"], [])
        self.assertEqual(res["kpi"]["total_employees"], 0)
        # Options stay consistent: the job list for Engineering does not
        # contain the Sales job, so the client clears the stale selection.
        self.assertNotIn(self.job_sales.id,
                         self._option_ids(res, "job_positions"))

    def test_17_no_results_scenario(self):
        res = self._dash(department_id=self.dept_empty.id)
        self.assertEqual(res["matrix"]["employees"], [])
        self.assertEqual(res["kpi"]["present_today"], 0)
        self.assertEqual(res["kpi"]["absent_today"], 0)
        self.assertEqual(res["kpi"]["attendance_rate"], 0)

    # ── 17–18: KPI/matrix consistency from ONE dataset ───────────────────

    def test_18_kpi_and_matrix_use_same_filtered_data(self):
        full = self._dash(department_id=self.dept_eng.id)
        self.assertEqual(full["kpi"]["present_today"], 3)
        matrix_hours = round(sum(
            e["worked_hours"] for e in full["matrix"]["employees"]), 1)
        self.assertEqual(matrix_hours, full["kpi"]["total_hours_today"])
        self.assertEqual(matrix_hours, 19.0)  # alice 9h + bob 7h + eve 3h

        late = self._dash(department_id=self.dept_eng.id, status="late")
        self.assertEqual(late["kpi"]["late_today"], 1)
        self.assertEqual(late["kpi"]["present_today"], 1)
        matrix_hours = round(sum(
            e["worked_hours"] for e in late["matrix"]["employees"]), 1)
        self.assertEqual(matrix_hours, late["kpi"]["total_hours_today"])
        self.assertEqual(matrix_hours, 7.0)  # bob 10:00–17:00

    def test_19_options_are_dynamic_not_hardcoded(self):
        res = self._dash()
        # Departments with no employees are not offered.
        dept_ids = self._option_ids(res, "departments")
        self.assertIn(self.dept_eng.id, dept_ids)
        self.assertNotIn(self.dept_empty.id, dept_ids)
        # Status list is the canonical engine set + day-level statuses
        # (absent / leave / holiday — holiday = a Public Holiday).
        # half_day is no longer offered (classification removed).
        status_ids = self._option_ids(res, "statuses")
        self.assertEqual(status_ids, [
            "present", "late", "early_out", "late_early",
            "missing_checkout", "absent", "leave", "holiday",
        ])
        # Punch types are the three business categories.
        self.assertEqual(self._option_ids(res, "punch_types"),
                         ["face", "fingerprint", "manual"])

    # ── Access control: filters must not weaken self-service isolation ───

    def test_20_self_service_ignores_all_filters(self):
        group_user = self.env.ref("base.group_user")
        user = self.env["res.users"].with_context(
            no_reset_password=True,
        ).create({
            "name": "DashF Self User",
            "login": "dashf_self_user",
            "email": "dashf_self_user@example.com",
        })
        group_user.sudo().write({"user_ids": [(4, user.id)]})
        # The viewer's own employee — different department, own record.
        own = self.env["hr.employee"].create({
            "name": "DashF Self Emp",
            "department_id": self.dept_sales.id,
            "user_id": user.id,
        })
        self.env["hr.attendance"].create({
            "employee_id": own.id,
            "check_in": datetime.combine(
                self.test_day, datetime.min.time()).replace(hour=8),
            "check_out": datetime.combine(
                self.test_day, datetime.min.time()).replace(hour=17),
        })
        res = self.dash_model.with_user(user).get_dashboard_data(
            period="this_month",
            month=self.test_day.month,
            year=self.test_day.year,
            # Tampered filters must all be ignored for a non-HR viewer:
            department_id=self.dept_eng.id,
            employee_id=self.alice.id,
            status="late",
            punch_type="fingerprint",
            device_id="DASHF-DEV-B",
        )
        self.assertEqual([e["name"] for e in res["matrix"]["employees"]],
                         ["DashF Self Emp"])
        self.assertEqual(res["kpi"]["total_employees"], 1)
