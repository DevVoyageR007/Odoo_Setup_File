"""Phase 4 — Live UI access control (My Attendance / HR Attendance).

Guarantees under test:

  - ``hr.attendance.dashboard`` is readable by ``base.group_user`` so the
    "My Attendance" self-service menu loads for regular employees.
  - A non-HR user is *always* scoped to their own ``hr.employee`` record and
    can never read another employee's attendance — even by passing another id.
  - HR officers still see the full (all-employee) dashboard.
  - KPI aggregates are scoped to the active employee/department filter.
"""

from datetime import datetime

from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_live_ui")
class TestLiveUiAccess(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.dashboard = cls.env["hr.attendance.dashboard"]

        group_user = cls.env.ref("base.group_user")
        group_officer = cls.env.ref("hr_attendance.group_hr_attendance_officer")

        def _make_user(name, login, groups):
            # Odoo 19: ``res.users.groups_id`` is gone — assign groups from the
            # group side via ``res.groups.user_ids``.
            user = cls.env["res.users"].with_context(
                no_reset_password=True,
            ).create({
                "name": name,
                "login": login,
                "email": f"{login}@example.com",
            })
            for group in groups:
                group.sudo().write({"user_ids": [(4, user.id)]})
            return user

        # ── Users ──────────────────────────────────────────────────────
        cls.user_emp = _make_user(
            "Regular Employee", "regular_employee_liveui", [group_user],
        )
        cls.user_noemp = _make_user(
            "No-Employee User", "no_employee_liveui", [group_user],
        )
        cls.user_hr = _make_user(
            "HR Officer", "hr_officer_liveui", [group_user, group_officer],
        )

        # ── Employees ──────────────────────────────────────────────────
        cls.emp_me = cls.env["hr.employee"].create({
            "name": "Emp Me", "barcode": "991001", "user_id": cls.user_emp.id,
        })
        cls.emp_other = cls.env["hr.employee"].create({
            "name": "Emp Other", "barcode": "991002",
        })

        # ── Live attendance for today ──────────────────────────────────
        now = datetime.now()
        cls.env["hr.attendance"].create({
            "employee_id": cls.emp_me.id,
            "check_in": now.replace(hour=9, minute=0, second=0, microsecond=0),
            "check_out": now.replace(hour=18, minute=0, second=0, microsecond=0),
        })
        cls.env["hr.attendance"].create({
            "employee_id": cls.emp_other.id,
            "check_in": now.replace(hour=9, minute=5, second=0, microsecond=0),
            "check_out": now.replace(hour=17, minute=30, second=0, microsecond=0),
        })

    # ── Access rights ─────────────────────────────────────────────────────

    def test_01_user_can_read_dashboard_model(self):
        from odoo.exceptions import AccessError
        try:
            self.env["hr.attendance.dashboard"].with_user(self.user_emp).check_access("read")
        except AccessError:
            self.fail(
                "A regular employee must be able to read hr.attendance.dashboard "
                "so the My Attendance menu loads."
            )

    # ── Self-service scoping ──────────────────────────────────────────────

    def test_02_non_hr_user_forced_to_own_employee(self):
        data = self.dashboard.with_user(self.user_emp).get_dashboard_data(
            period="today",
        )
        ids = [e["id"] for e in data["matrix"]["employees"]]
        self.assertEqual(ids, [self.emp_me.id])

    def test_03_non_hr_user_cannot_read_other_employee(self):
        data = self.dashboard.with_user(self.user_emp).get_dashboard_data(
            period="today", employee_id=self.emp_other.id,
        )
        ids = [e["id"] for e in data["matrix"]["employees"]]
        self.assertEqual(ids, [self.emp_me.id])

    def test_04_non_hr_no_employee_gets_empty_matrix(self):
        data = self.dashboard.with_user(self.user_noemp).get_dashboard_data(
            period="today",
        )
        self.assertEqual(data["matrix"]["employees"], [])
        self.assertEqual(data["department_summary"], [])
        self.assertEqual(data["recent_records"], [])

    def test_05_non_hr_cell_detail_scoped(self):
        today = datetime.now().strftime("%Y-%m-%d")
        records = self.dashboard.with_user(self.user_emp).get_cell_detail(
            self.emp_other.id, today,
        )
        self.assertEqual(records, [])

    def test_06_non_hr_employee_detail_scoped(self):
        detail = self.dashboard.with_user(self.user_emp).get_employee_detail(
            self.emp_other.id,
        )
        self.assertIsNone(detail)

    def test_07_non_hr_employee_status_scoped(self):
        status = self.dashboard.with_user(self.user_emp).get_employee_status(
            self.emp_other.id,
        )
        self.assertEqual(status, {"employee": None})

    def test_08_non_hr_department_breakdown_empty(self):
        self.assertEqual(
            self.dashboard.with_user(self.user_emp).get_department_breakdown(),
            [],
        )

    def test_09_non_hr_device_status_empty(self):
        result = self.dashboard.with_user(self.user_emp).get_device_status()
        self.assertEqual(result["devices"], [])
        self.assertEqual(result["total_devices"], 0)

    def test_10_non_hr_testing_panel_denied(self):
        self.assertEqual(
            self.dashboard.with_user(self.user_emp).get_scenarios(),
            [],
        )
        self.assertEqual(
            self.dashboard.with_user(self.user_emp).trigger_test_scenario(
                "normal_day", self.emp_me.id,
            ),
            {"success": False, "message": "Not permitted."},
        )

    def test_11_non_hr_recent_activity_is_a_list(self):
        # The raw device log lives in usl_hr_payroll (a higher module); when
        # absent this must degrade gracefully rather than raise.
        records = self.dashboard.with_user(self.user_emp).get_recent_activity(20)
        self.assertIsInstance(records, list)

    # ── HR still sees everything ──────────────────────────────────────────

    def test_12_hr_user_sees_all_employees(self):
        data = self.dashboard.with_user(self.user_hr).get_dashboard_data(
            period="today",
        )
        ids = {e["id"] for e in data["matrix"]["employees"]}
        self.assertIn(self.emp_me.id, ids)
        self.assertIn(self.emp_other.id, ids)

    def test_13_kpi_scoped_to_employee_filter(self):
        data = self.dashboard.with_user(self.user_hr).get_dashboard_data(
            period="today", employee_id=self.emp_me.id,
        )
        self.assertEqual(data["kpi"]["total_employees"], 1)
