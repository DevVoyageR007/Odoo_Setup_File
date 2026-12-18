"""Attendance access levels — 4-tier matrix (spec §10/§14).

Covers the exclusive access levels configured on the user form
(Settings → Users → Attendances):

  1. No Attendance Access      (usl_attendances.group_attendance_no_access)
  2. Employee: My Attendance   (default; stock own_reader implied by
                                base.group_user)
  3. Officer: Manage all       (stock group_hr_attendance_user)
  4. Administrator             (stock group_hr_attendance_manager)

Guarantees under test, per level:

  - menu visibility (My Attendance / management dashboard / stock app)
  - dashboard RPC access (management view vs self-service view)
  - own vs other employees' attendance (incl. tampered employee_id)
  - no-employee fallback (safe empty payload, never another employee)
  - Officer/Administrator management rights do NOT leak into My Attendance
  - role transitions take effect without code-level special cases
"""

from datetime import datetime, timedelta

from odoo.exceptions import AccessError
from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_access_levels")
class TestAccessLevelsBase(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.dashboard = cls.env["hr.attendance.dashboard"]

        group_user = cls.env.ref("base.group_user")
        group_officer = cls.env.ref("hr_attendance.group_hr_attendance_officer")
        group_all = cls.env.ref("hr_attendance.group_hr_attendance_user")
        group_manager = cls.env.ref("hr_attendance.group_hr_attendance_manager")
        group_no_access = cls.env.ref("usl_attendances.group_attendance_no_access")

        cls._counter = 0

        def _make_user(name, login, groups):
            # Odoo 19: res.users.groups_id is gone — assign groups from the
            # group side via res.groups.user_ids (explicit membership).
            # Login includes the class name: every test class re-runs this
            # setup, and logins must never collide.
            cls._counter += 1
            user = cls.env["res.users"].with_context(
                no_reset_password=True,
            ).create({
                "name": name,
                "login": f"{login}_{type(cls).__name__}_{cls._counter}",
                "email": f"{login}_{cls._counter}@example.com",
            })
            for group in groups:
                group.sudo().write({"user_ids": [(4, user.id)]})
            return user

        def _make_employee(name, barcode, user=None):
            vals = {"name": name, "barcode": barcode}
            if user:
                vals["user_id"] = user.id
            return cls.env["hr.employee"].create(vals)

        # ── Level 1: No Attendance Access (linked employee, has data) ──
        cls.user_no_access = _make_user(
            "No Access User", "lvl_no_access", [group_user, group_no_access],
        )
        cls.emp_no_access = _make_employee(
            "Emp NoAccess", "990101", cls.user_no_access,
        )

        # ── Level 2: Employee — linked ─────────────────────────────────
        cls.user_emp = _make_user("Linked Employee", "lvl_employee", [group_user])
        cls.emp_a = _make_employee("Emp A Linked", "990102", cls.user_emp)

        # Second linked employee for mutual-isolation checks
        cls.user_emp2 = _make_user("Linked Employee Two", "lvl_employee2", [group_user])
        cls.emp_b = _make_employee("Emp B Linked", "990103", cls.user_emp2)

        # ── Level 2: Employee — NOT linked ─────────────────────────────
        cls.user_emp_noemp = _make_user(
            "Unlinked Employee", "lvl_employee_noemp", [group_user],
        )

        # ── Level 3: Officer — linked ──────────────────────────────────
        cls.user_officer = _make_user(
            "Linked Officer", "lvl_officer", [group_user, group_all],
        )
        cls.emp_officer = _make_employee("Emp Officer", "990104", cls.user_officer)

        # ── Level 3: Officer — NOT linked (the "Santanu" case) ─────────
        cls.user_officer_noemp = _make_user(
            "Unlinked Officer", "lvl_officer_noemp", [group_user, group_all],
        )

        # ── Level 4: Administrator — linked ────────────────────────────
        cls.user_admin = _make_user(
            "Linked Admin", "lvl_admin", [group_user, group_manager],
        )
        cls.emp_admin = _make_employee("Emp Admin", "990105", cls.user_admin)

        # ── Level 4: Administrator — NOT linked ────────────────────────
        cls.user_admin_noemp = _make_user(
            "Unlinked Admin", "lvl_admin_noemp", [group_user, group_manager],
        )

        # An employee with no user at all (officers must still manage them)
        cls.emp_plain = _make_employee("AAA Plain Employee", "990106")

        # ── Attendance data for everyone ───────────────────────────────
        now = datetime.now()
        cls.att_records = cls.env["hr.attendance"]
        for emp in (cls.emp_no_access, cls.emp_a, cls.emp_b, cls.emp_officer,
                    cls.emp_admin, cls.emp_plain):
            cls.att_records |= cls.env["hr.attendance"].create({
                "employee_id": emp.id,
                "check_in": now.replace(hour=9, minute=0, second=0, microsecond=0),
                "check_out": now.replace(hour=18, minute=0, second=0, microsecond=0),
            })

        # Menu ids (module data — identical on any database)
        cls.menu_my = cls.env.ref("usl_attendances.menu_my_attendance")
        cls.menu_dash = cls.env.ref("usl_attendances.menu_attendance_dashboard")
        cls.menu_root = cls.env.ref("hr_attendance.menu_hr_attendance_root")
        cls.menu_mgmt = cls.env.ref(
            "hr_attendance.menu_hr_attendance_view_attendances_management",
        )
        cls.menu_requests = cls.env.ref("usl_attendances.menu_manual_attendance_hr")
        cls.action_manual = cls.env.ref("hr_attendance.hr_attendance_management_action")

    # ── Helpers ───────────────────────────────────────────────────────────

    def _visible_menus(self, user):
        return set(
            self.env["ir.ui.menu"].with_user(user)._visible_menu_ids()
        )

    def _matrix_ids(self, user, **kwargs):
        data = self.dashboard.with_user(user).get_dashboard_data(**kwargs)
        return [e["id"] for e in data["matrix"]["employees"]]

    def _set_groups(self, user, groups):
        """Rewrite the user's explicit attendance-tier groups (simulates the
        exclusive privilege selector on the user form)."""
        user.sudo().write({"group_ids": [(6, 0, groups.ids)]})


@tagged("post_install", "-at_install", "usl_access_levels")
class TestLevel1NoAccess(TestAccessLevelsBase):

    def test_01_no_access_denied_dashboard_rpc(self):
        for kwargs in ({}, {"self_service": True}):
            with self.assertRaises(AccessError):
                self.dashboard.with_user(self.user_no_access).get_dashboard_data(
                    **kwargs
                )

    def test_02_no_access_denied_every_endpoint(self):
        dash = self.dashboard.with_user(self.user_no_access)
        with self.assertRaises(AccessError):
            dash.get_kpi_summary()
        with self.assertRaises(AccessError):
            dash.get_employee_status(self.emp_no_access.id)
        with self.assertRaises(AccessError):
            dash.get_cell_detail(
                self.emp_no_access.id, datetime.now().strftime("%Y-%m-%d"),
            )
        with self.assertRaises(AccessError):
            dash.get_employee_detail(self.emp_no_access.id)
        with self.assertRaises(AccessError):
            dash.get_recent_activity()
        with self.assertRaises(AccessError):
            dash.get_my_employee_id()
        with self.assertRaises(AccessError):
            dash.check_for_updates()

    def test_03_no_access_cannot_read_own_attendance(self):
        # The user HAS an employee with attendance data — the deny record
        # rule must still block every row for them.
        records = self.env["hr.attendance"].with_user(self.user_no_access).search(
            [("employee_id", "=", self.emp_no_access.id)],
        )
        self.assertEqual(records.ids, [])

    def test_04_no_access_cannot_create_attendance(self):
        # A fresh calendar day: the module's day-based create() dedup would
        # otherwise reroute a same-day create to write() on the existing
        # record instead of performing a real create.
        fresh_day = (datetime.now() - timedelta(days=1)).replace(
            hour=9, minute=0, second=0, microsecond=0,
        )
        with self.assertRaises(AccessError):
            self.env["hr.attendance"].with_user(self.user_no_access).create({
                "employee_id": self.emp_no_access.id,
                "check_in": fresh_day,
            })

    def test_05_no_access_menus_hidden(self):
        visible = self._visible_menus(self.user_no_access)
        self.assertNotIn(self.menu_my.id, visible)
        self.assertNotIn(self.menu_dash.id, visible)
        self.assertNotIn(self.menu_root.id, visible)

    def test_06_no_access_does_not_affect_officers(self):
        # Management view: an officer still reads the deny-user's rows.
        records = self.env["hr.attendance"].with_user(self.user_officer).search(
            [("employee_id", "=", self.emp_no_access.id)],
        )
        self.assertEqual(len(records), 1)


@tagged("post_install", "-at_install", "usl_access_levels")
class TestLevel2Employee(TestAccessLevelsBase):

    def test_01_menus(self):
        visible = self._visible_menus(self.user_emp)
        self.assertIn(self.menu_my.id, visible)
        self.assertNotIn(self.menu_dash.id, visible)
        self.assertNotIn(self.menu_root.id, visible)

    def test_02_own_attendance_only(self):
        self.assertEqual(self._matrix_ids(self.user_emp), [self.emp_a.id])

    def test_03_tampered_employee_id_ignored(self):
        ids = self._matrix_ids(
            self.user_emp, employee_id=self.emp_b.id,
        )
        self.assertEqual(ids, [self.emp_a.id])
        ids = self._matrix_ids(
            self.user_emp, employee_id=self.emp_plain.id, self_service=True,
        )
        self.assertEqual(ids, [self.emp_a.id])

    def test_04_cell_detail_employee_detail_status_scoped(self):
        today = datetime.now().strftime("%Y-%m-%d")
        dash = self.dashboard.with_user(self.user_emp)
        self.assertEqual(dash.get_cell_detail(self.emp_b.id, today), [])
        self.assertIsNone(dash.get_employee_detail(self.emp_b.id))
        self.assertEqual(
            dash.get_employee_status(self.emp_b.id), {"employee": None},
        )
        # The same endpoints still return data for their OWN employee.
        self.assertTrue(dash.get_cell_detail(self.emp_a.id, today))
        detail = dash.get_employee_detail(self.emp_a.id)
        self.assertEqual(detail["employee"]["employee_id"], self.emp_a.id)

    def test_05_mutual_isolation(self):
        self.assertEqual(self._matrix_ids(self.user_emp), [self.emp_a.id])
        self.assertEqual(self._matrix_ids(self.user_emp2), [self.emp_b.id])

    def test_06_no_employee_linked_safe_empty_payload(self):
        data = self.dashboard.with_user(self.user_emp_noemp).get_dashboard_data()
        self.assertEqual(data["matrix"]["employees"], [])
        self.assertEqual(data["matrix"]["dates"], [])
        self.assertEqual(data["department_summary"], [])
        self.assertEqual(data["recent_records"], [])
        self.assertIsNone(data["current_employee"])
        self.assertEqual(data["kpi"]["total_employees"], 0)

    def test_07_no_employee_linked_self_service_too(self):
        data = self.dashboard.with_user(self.user_emp_noemp).get_dashboard_data(
            self_service=True,
        )
        self.assertEqual(data["matrix"]["employees"], [])
        self.assertIsNone(data["current_employee"])
        # KPI summary must NOT leak company-wide aggregates to an
        # unlinked self-service viewer.
        kpi = self.dashboard.with_user(self.user_emp_noemp).get_kpi_summary(
            self_service=True,
        )
        self.assertEqual(kpi["kpi"]["total_employees"], 0)
        self.assertEqual(kpi["kpi"]["present_today"], 0)

    def test_08_employee_cannot_manage_records(self):
        # Employee tier: read-own only, no create/write/unlink.
        # Fresh day — see test_04 in TestLevel1NoAccess for why.
        fresh_day = (datetime.now() - timedelta(days=1)).replace(
            hour=9, minute=0, second=0, microsecond=0,
        )
        with self.assertRaises(AccessError):
            self.env["hr.attendance"].with_user(self.user_emp).create({
                "employee_id": self.emp_a.id,
                "check_in": fresh_day,
            })

    def test_09_own_row_survives_company_mismatch(self):
        # Regression: the self-service matrix used the generic
        # active/company employee pool, which DROPPED the viewer's own
        # row whenever the employee's company was not in the user's
        # allowed companies (→ empty "My Attendance" for those users).
        company_b = self.env["res.company"].create({"name": "Company B"})
        # Employee of user_emp moved to another company the user cannot see.
        self.emp_a.company_id = company_b.id
        # (users are not granted company B)
        data = self.dashboard.with_user(self.user_emp).get_dashboard_data(
            self_service=True,
        )
        self.assertEqual(
            [e["id"] for e in data["matrix"]["employees"]],
            [self.emp_a.id],
        )
        self.assertEqual(
            data["current_employee"]["id"], self.emp_a.id,
        )
        # KPI summary must stay self-scoped too.
        kpi = self.dashboard.with_user(self.user_emp).get_kpi_summary(
            self_service=True,
        )
        self.assertEqual(kpi["kpi"]["total_employees"], 1)


@tagged("post_install", "-at_install", "usl_access_levels")
class TestLevel3Officer(TestAccessLevelsBase):

    def test_01_menus_both_views(self):
        visible = self._visible_menus(self.user_officer)
        self.assertIn(self.menu_my.id, visible)
        self.assertIn(self.menu_dash.id, visible)
        self.assertIn(self.menu_root.id, visible)

    def test_02_management_view_all_employees(self):
        ids = set(self._matrix_ids(self.user_officer))
        for emp in (self.emp_a, self.emp_b, self.emp_plain, self.emp_officer):
            self.assertIn(emp.id, ids)

    def test_03_my_attendance_scoped_to_own_employee(self):
        # Management permission must NOT turn My Attendance into an
        # all-employees page.
        ids = self._matrix_ids(self.user_officer, self_service=True)
        self.assertEqual(ids, [self.emp_officer.id])

    def test_04_my_attendance_tampering_ignored(self):
        ids = self._matrix_ids(
            self.user_officer, employee_id=self.emp_b.id, self_service=True,
        )
        self.assertEqual(ids, [self.emp_officer.id])

    def test_05_detail_endpoints_respect_self_service(self):
        today = datetime.now().strftime("%Y-%m-%d")
        dash = self.dashboard.with_user(self.user_officer)
        # Management mode: other employees' detail is allowed.
        self.assertTrue(dash.get_cell_detail(self.emp_b.id, today))
        self.assertEqual(
            dash.get_employee_detail(self.emp_b.id)["employee"]["employee_id"],
            self.emp_b.id,
        )
        # Self-service mode: other employees' detail is refused.
        self.assertEqual(
            dash.get_cell_detail(self.emp_b.id, today, self_service=True), [],
        )
        self.assertIsNone(
            dash.get_employee_detail(self.emp_b.id, self_service=True),
        )
        self.assertEqual(
            dash.get_employee_status(self.emp_b.id, self_service=True),
            {"employee": None},
        )

    def test_06_officer_without_employee_never_sees_others(self):
        # The reported bug: an HR-tier user with no linked employee must
        # get the safe empty state in My Attendance — never the first
        # employee in alphabetical order (here "AAA Plain Employee").
        data = self.dashboard.with_user(self.user_officer_noemp).get_dashboard_data(
            self_service=True,
        )
        self.assertEqual(data["matrix"]["employees"], [])
        self.assertIsNone(data["current_employee"])
        # Management view is unaffected by the missing employee link.
        self.assertTrue(
            self._matrix_ids(self.user_officer_noemp),
            "Officer management view must keep working without an employee link.",
        )


@tagged("post_install", "-at_install", "usl_access_levels")
class TestLevel4Administrator(TestAccessLevelsBase):

    def test_01_menus_both_views(self):
        visible = self._visible_menus(self.user_admin)
        self.assertIn(self.menu_my.id, visible)
        self.assertIn(self.menu_dash.id, visible)
        self.assertIn(self.menu_root.id, visible)

    def test_02_management_view_all_employees(self):
        ids = set(self._matrix_ids(self.user_admin))
        for emp in (self.emp_a, self.emp_b, self.emp_plain, self.emp_admin):
            self.assertIn(emp.id, ids)

    def test_03_my_attendance_scoped_to_own_employee(self):
        ids = self._matrix_ids(self.user_admin, self_service=True)
        self.assertEqual(ids, [self.emp_admin.id])

    def test_04_administrator_without_employee_safe_empty(self):
        data = self.dashboard.with_user(self.user_admin_noemp).get_dashboard_data(
            self_service=True,
        )
        self.assertEqual(data["matrix"]["employees"], [])
        self.assertIsNone(data["current_employee"])


@tagged("post_install", "-at_install", "usl_access_levels")
class TestManualAttendanceMenuRemoved(TestAccessLevelsBase):
    """The "Manual Attendance" submenu under the Attendances root was
    removed from the module (v19.0.1.5.0) — it duplicated the stock
    "Management" entry point.  These tests pin the removal so the menu
    can never reappear on any database this module is installed on:

      - the XML ID must not resolve (no lingering record after upgrade)
      - no menu named exactly "Manual Attendance" may sit under the
        Attendances root
      - officers/administrators keep a working entry point: the stock
        "Management" menu still binds the stock
        ``hr_attendance.hr_attendance_management_action`` (no duplicate
        action/view), and the "Manual Attendance Requests" queue stays.
    """

    def test_01_menu_xmlid_gone(self):
        # Regression guard: a removed menuitem must never come back.
        res_id = self.env["ir.model.data"]._xmlid_to_res_id(
            "usl_attendances.menu_manual_attendance",
            raise_if_not_found=False,
        )
        self.assertFalse(res_id, "menu_manual_attendance must not exist")

    def test_02_no_manual_attendance_menu_under_root(self):
        leftovers = self.env["ir.ui.menu"].sudo().search([
            ("parent_id", "=", self.menu_root.id),
            ("name", "=", "Manual Attendance"),
        ])
        self.assertEqual(leftovers.ids, [])

    def test_03_stock_management_menu_still_binds_stock_action(self):
        self.assertEqual(
            self.menu_mgmt.action.id, self.action_manual.id,
        )
        self.assertEqual(self.action_manual.res_model, "hr.attendance")
        self.assertEqual(self.action_manual.view_mode, "list,form")

    def test_04_officer_entry_points_intact(self):
        visible = self._visible_menus(self.user_officer)
        self.assertIn(self.menu_mgmt.id, visible)
        self.assertIn(self.menu_requests.id, visible)

    def test_05_admin_entry_points_intact(self):
        visible = self._visible_menus(self.user_admin)
        self.assertIn(self.menu_mgmt.id, visible)
        self.assertIn(self.menu_requests.id, visible)

    def test_06_employee_cannot_open_action_data(self):
        # Belt-and-braces: even if the URL is reached, the Employee's
        # own_reader record rule only allows own rows and the model's
        # write/create ACLs are absent for plain employees.  Reading is
        # fine (own rows only); writing is blocked.
        fresh_day = (datetime.now() - timedelta(days=1)).replace(
            hour=9, minute=0, second=0, microsecond=0,
        )
        with self.assertRaises(AccessError):
            self.env["hr.attendance"].with_user(self.user_emp).create({
                "employee_id": self.emp_a.id,
                "check_in": fresh_day,
            })

    def test_07_officer_can_use_management_action_data(self):
        # Smoke test: the stock action's target model lets the officer
        # write — removing the duplicate menu removed no rights.
        fresh_day = (datetime.now() - timedelta(days=1)).replace(
            hour=8, minute=30, second=0, microsecond=0,
        )
        rec = self.env["hr.attendance"].with_user(self.user_officer).create({
            "employee_id": self.emp_plain.id,
            "check_in": fresh_day,
        })
        self.assertTrue(rec.exists())


@tagged("post_install", "-at_install", "usl_access_levels")
class TestRoleTransitions(TestAccessLevelsBase):
    """Spec §14: after each change, permissions must reflect the new role."""

    def _fresh_user_with_employee(self):
        # A brand-new dynamic user (no hardcoded ids anywhere) with a
        # linked employee and one attendance record.
        group_user = self.env.ref("base.group_user")
        self._counter += 1
        user = self.env["res.users"].with_context(
            no_reset_password=True,
        ).create({
            "name": f"Transition User {self._counter}",
            "login": f"lvl_transition_{self._counter}",
            "email": f"lvl_transition_{self._counter}@example.com",
        })
        group_user.sudo().write({"user_ids": [(4, user.id)]})
        emp = self.env["hr.employee"].create({
            "name": f"Emp Transition {self._counter}",
            "barcode": f"9902{self._counter:02d}",
            "user_id": user.id,
        })
        now = datetime.now()
        self.env["hr.attendance"].create({
            "employee_id": emp.id,
            "check_in": now.replace(hour=9, minute=0, second=0, microsecond=0),
            "check_out": now.replace(hour=18, minute=0, second=0, microsecond=0),
        })
        return user, emp

    def test_01_employee_to_officer(self):
        user, emp = self._fresh_user_with_employee()
        group_user = self.env.ref("base.group_user")
        group_all = self.env.ref("hr_attendance.group_hr_attendance_user")
        self._set_groups(user, group_user + group_all)
        # Management view now sees other employees…
        ids = set(self._matrix_ids(user))
        self.assertIn(self.emp_a.id, ids)
        # …while My Attendance stays self-service.
        self.assertEqual(self._matrix_ids(user, self_service=True), [emp.id])

    def test_02_officer_to_employee(self):
        user, emp = self._fresh_user_with_employee()
        group_user = self.env.ref("base.group_user")
        group_all = self.env.ref("hr_attendance.group_hr_attendance_user")
        self._set_groups(user, group_user + group_all)
        self.assertIn(self.emp_a.id, set(self._matrix_ids(user)))
        # Drop back to employee level.
        self._set_groups(user, group_user)
        self.assertEqual(self._matrix_ids(user), [emp.id])

    def test_03_employee_to_no_access(self):
        user, emp = self._fresh_user_with_employee()
        group_user = self.env.ref("base.group_user")
        group_no_access = self.env.ref("usl_attendances.group_attendance_no_access")
        self.assertEqual(self._matrix_ids(user), [emp.id])
        self._set_groups(user, group_user + group_no_access)
        with self.assertRaises(AccessError):
            self._matrix_ids(user)

    def test_04_no_access_to_employee(self):
        user, emp = self._fresh_user_with_employee()
        group_user = self.env.ref("base.group_user")
        group_no_access = self.env.ref("usl_attendances.group_attendance_no_access")
        self._set_groups(user, group_user + group_no_access)
        with self.assertRaises(AccessError):
            self._matrix_ids(user)
        self._set_groups(user, group_user)
        self.assertEqual(self._matrix_ids(user), [emp.id])

    def test_05_officer_to_administrator_and_back(self):
        user, emp = self._fresh_user_with_employee()
        group_user = self.env.ref("base.group_user")
        group_all = self.env.ref("hr_attendance.group_hr_attendance_user")
        group_manager = self.env.ref("hr_attendance.group_hr_attendance_manager")
        self._set_groups(user, group_user + group_all)
        before = set(self._matrix_ids(user))
        self._set_groups(user, group_user + group_manager)
        self.assertEqual(set(self._matrix_ids(user)), before)
        self.assertEqual(self._matrix_ids(user, self_service=True), [emp.id])
        self._set_groups(user, group_user + group_all)
        self.assertEqual(set(self._matrix_ids(user)), before)
        self.assertEqual(self._matrix_ids(user, self_service=True), [emp.id])
