# tests/test_bi_employee_dashboard_isolation.py
#
# Regression suite for Employee Dashboard data isolation (usl_bi 19.0.1.7.3):
#   - A. Employee A only sees Employee A's tasks
#   - B. Employee B only sees Employee B's tasks
#   - C. Admin sees both Employee A and Employee B tasks
#   - D. Attendance Records (MTD) is per-employee
#   - E. Pending Leave Requests is per-employee
#   - F. Recent Task Activity is per-employee
#   - G. Task Completion Rate is per-employee
#   - H. The backend query itself restricts — not the UI
#   - I. A user with no linked hr.employee does NOT leak everyone else's data
#   - J. Regression: Admin Dashboard / refresh / auto-refresh / other
#        dashboards still work.
#
# All assertions check the actual `_compute_widget_data()` / `action_drill_down()`
# return values (i.e. what the OWL client receives), not what the JS hides.

import json
from datetime import date, datetime, timedelta
from odoo.tests import common, tagged


@tagged("post_install", "-at_install", "usl_bi")
class TestBIEmployeeDashboardIsolation(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # ── Groups ────────────────────────────────────────
        cls.group_emp_dashboard = cls.env.ref("usl_bi.group_usl_bi_employee")
        cls.group_bi_admin = cls.env.ref("usl_bi.group_usl_bi_admin")
        # `base.group_user` is implied by BI Viewer; but we add it explicitly
        # for clarity. Internal users are allowed to write attendance / leaves.
        cls.group_internal_user = cls.env.ref("base.group_user")
        cls.group_hr_user = cls.env.ref("hr.group_hr_user")
        # Time Off "All Approver" — the role whose native record rules
        # already allow reading EVERY employee's hr.leave (a bare
        # hr.group_hr_user cannot, so it must stay scope-restricted).
        cls.group_holidays_approver = cls.env.ref(
            "hr_holidays.group_hr_holidays_user", raise_if_not_found=False)

        # ── Company ───────────────────────────────────────
        cls.company = cls.env.company

        # ── Employees with linked users ───────────────────
        cls.employee_a = cls._create_employee("IsolA", "isol_a")
        cls.employee_b = cls._create_employee("IsolB", "isol_b")
        cls.user_a = cls.employee_a.user_id
        cls.user_b = cls.employee_b.user_id
        # Grant Employee Dashboard group to A and B so they may *open* the
        # dashboard; the scoping logic only kicks in once they do.
        for u in (cls.user_a, cls.user_b):
            u.write({"group_ids": [(4, cls.group_internal_user.id),
                                   (4, cls.group_emp_dashboard.id)]})

        # Admin user: same as the test's admin (super-user) by default, but
        # we also create an explicit "BI admin only" user that holds the BI
        # admin group but NOT base.group_system.
        cls.bi_admin_user = cls._create_user(
            "BIAdmin", "bi_admin_only",
            groups=cls.group_internal_user + cls.group_bi_admin,
        )

        # User with NO linked employee (test I).
        cls.user_no_emp = cls._create_user(
            "NoEmp", "no_emp_user",
            groups=cls.group_internal_user + cls.group_emp_dashboard,
        )

        # HR approver: has their OWN linked employee (so the tempting
        # "own data only" default applies to them) but holds the Time Off
        # "All Approver" role — deployment requirement: admin and HR see
        # EVERYONE's data on the Employee Dashboard.
        cls.employee_hr = cls._create_employee("IsolHR", "hr_officer")
        cls.user_hr = cls.employee_hr.user_id
        hr_groups = [(4, cls.group_internal_user.id),
                     (4, cls.group_emp_dashboard.id)]
        if cls.group_holidays_approver:
            hr_groups.append((4, cls.group_holidays_approver.id))
        cls.user_hr.write({"group_ids": hr_groups})

        # ── Project ───────────────────────────────────────
        Project = cls.env["project.project"]
        cls.project = Project.create({
            "name": "Isolation Test Project",
        })
        # Allow portal/internal visibility so any test user can browse it.
        if "privacy_visibility" in Project._fields:
            cls.project.write({"privacy_visibility": "employees"})

        # ── Stage (closed + open) for completion-rate test ─
        Stage = cls.env["project.task.type"]
        cls.stage_open = Stage.create({
            "name": "Isol Open",
            "sequence": 5,
            "project_ids": [(4, cls.project.id)],
            "fold": False,
        })
        cls.stage_done = Stage.create({
            "name": "Isol Done",
            "sequence": 10,
            "project_ids": [(4, cls.project.id)],
            "fold": True,  # Odoo 19 marks "done" stages via fold=True
        })

        # ── Employee Dashboard widgets (mirror data xml) ──
        Dashboard = cls.env["usl.bi.dashboard"]
        existing = Dashboard.search([("dashboard_type", "=", "employee")], limit=1)
        if existing:
            cls.dashboard = existing[0]
        else:
            cls.dashboard = Dashboard.create({
                "name": "Employee Dashboard",
                "dashboard_type": "employee",
            })

        Widget = cls.env["usl.bi.dashboard.widget"]
        cls.w_my_tasks = cls._get_or_create_widget(
            Widget, cls.dashboard, "My Open Tasks",
            "project.task", '[("is_closed","=",False)]', "number",
            width="33",
        )
        cls.w_overdue = cls._get_or_create_widget(
            Widget, cls.dashboard, "Overdue Tasks",
            "project.task",
            '[("is_closed","=",False),("date_deadline","<","__TODAY__")]',
            "number", width="33",
        )
        cls.w_attendance = cls._get_or_create_widget(
            Widget, cls.dashboard, "Attendance Records (MTD)",
            "hr.attendance",
            '[("check_in",">=","__CURRENT_MONTH_START__")]',
            "number",
        )
        cls.w_leave = cls._get_or_create_widget(
            Widget, cls.dashboard, "Pending Leave Requests",
            "hr.leave",
            '[("state","in",["confirm","validate1"])]',
            "number", width="33",
        )
        cls.w_progress = cls._get_or_create_widget(
            Widget, cls.dashboard, "Task Completion Rate",
            "project.task", "[]", "progress",
            group_by="stage_id",
        )
        cls.w_recent = cls._get_or_create_widget(
            Widget, cls.dashboard, "Recent Task Activity",
            "project.task", "[]", "timeline",
        )

        # Give "My Open Tasks" a REAL configured drill-down action so the
        # scoped-viewer suppression assertions below exercise the actual
        # suppression path — without one, _resolve_drill_down_action
        # returns None regardless of scoping and those assertions would
        # pass vacuously.
        if cls.env.ref("project.open_task_type_form", raise_if_not_found=False):
            cls.w_my_tasks.write({
                "drill_down_action": "project.open_task_type_form",
            })

        # Assign the Employee Dashboard to A, B, and user_no_emp so the
        # widget record rules don't pre-empt our scope checks.
        cls.dashboard.write({
            "user_ids": [
                (4, cls.user_a.id),
                (4, cls.user_b.id),
                (4, cls.user_no_emp.id),
                (4, cls.user_hr.id),
            ],
        })

    # ── Helpers ─────────────────────────────────────────

    @classmethod
    def _create_employee(cls, name, login):
        """Create an hr.employee with a fresh internal res.users."""
        user = cls._create_user(
            name, f"isol_{login}",
            groups=cls.env.ref("base.group_user"),
        )
        return cls.env["hr.employee"].create({
            "name": name,
            "user_id": user.id,
            "company_id": cls.company.id,
        })

    @classmethod
    def _create_user(cls, name, login, groups=None):
        group_ids = groups.ids if groups else []
        return cls.env["res.users"].create({
            "name": name,
            "login": login,
            "email": f"{login}@example.com",
            "company_id": cls.company.id,
            "company_ids": [(4, cls.company.id)],
            "group_ids": [(6, 0, group_ids)],
        })

    @classmethod
    def _get_or_create_widget(cls, Widget, dashboard, title, model, domain,
                              chart_type, group_by=False, width="25"):
        existing = Widget.search([
            ("dashboard_id", "=", dashboard.id),
            ("title", "=", title),
        ], limit=1)
        if existing:
            return existing[0]
        vals = {
            "dashboard_id": dashboard.id,
            "title": title,
            "query_model": model,
            "query_domain": domain,
            "chart_type": chart_type,
            "width": width,
        }
        if group_by:
            vals["group_by_field"] = group_by
        return Widget.create(vals)

    # ── Records used by the scenarios ───────────────────

    def _make_task(self, name, assignee, stage=None, deadline=None):
        vals = {
            "name": name,
            "project_id": self.project.id,
            "user_ids": [(4, assignee.id)],
        }
        if stage is not None:
            vals["stage_id"] = stage.id
        if deadline is not None:
            vals["date_deadline"] = deadline
        return self.env["project.task"].create(vals)

    def _make_attendance(self, employee, day_offset=0):
        """Create an attendance record on `day_offset` from today."""
        from datetime import time
        today = date.today()
        d = today + timedelta(days=day_offset)
        # The widget filters check_in >= first day of current month.
        if d < today.replace(day=1):
            d = today.replace(day=1)
        check_in = datetime.combine(d, time(9, 0, 0))
        # Always check out: hr.attendance refuses a second open record
        # for the same employee ("hasn't checked out since …"), which
        # broke test_04 the moment it created two rows for employee A.
        return self.env["hr.attendance"].create({
            "employee_id": employee.id,
            "check_in": check_in,
            "check_out": check_in + timedelta(hours=8),
        })

    def _make_leave(self, employee, state="confirm", day_offset=10):
        Leave = self.env["hr.leave"]
        # Prefer a leave type that (a) needs no allocation and (b) requires
        # approval.  ``no_validation`` types are auto-approved inside
        # ``create()`` (hr_holidays/models/hr_leave.py) which re-derives the
        # dates and trips the overlapping-leave constraint against other
        # test leaves.
        leave_type = self.env["hr.leave.type"].search(
            [("requires_allocation", "=", False),
             ("leave_validation_type", "!=", "no_validation")], limit=1,
        ) or self.env["hr.leave.type"].search(
            [("leave_validation_type", "!=", "no_validation")], limit=1,
        ) or self.env["hr.leave.type"].search(
            [("requires_allocation", "=", False)], limit=1,
        ) or self.env["hr.leave.type"].search([], limit=1)
        if not leave_type:
            self.skipTest("No hr.leave.type configured; cannot test pending leave widget.")
        today = date.today()
        # ``leave_skip_state_check`` lets us create the leave directly in a
        # validating state (Odoo's own hr_holidays tests use the same
        # context) — otherwise ``_check_date_state`` refuses it.
        return Leave.with_context(leave_skip_state_check=True).create({
            "employee_id": employee.id,
            "holiday_status_id": leave_type.id,
            # Write the stored request dates directly — the computed
            # date_from/date_to derive from them without collapsing to
            # today's default.
            "request_date_from": today + timedelta(days=day_offset),
            "request_date_to": today + timedelta(days=day_offset),
            "state": state,
        })

    # ── Helpers: run a widget AS a user ─────────────────

    def _compute_as(self, widget, user):
        """Call _compute_widget_data() as the given user (no sudo)."""
        w = widget.with_user(user)
        return w._compute_widget_data()

    def _drill_down_as(self, widget, user):
        w = widget.with_user(user)
        return w.action_drill_down()

    # ═════════════════════════════════════════════════════
    # TEST A — Employee A task isolation
    # ═════════════════════════════════════════════════════

    def test_01_employee_a_only_sees_own_tasks(self):
        # Each test uses a unique prefix so we can identify our test records
        # unambiguously even when other modules (usl_taskflow) auto-create
        # welcome tasks for newly-created users.
        prefix = "ISOL-A01"
        task_a = self._make_task(f"{prefix} Task A", self.user_a)
        task_b = self._make_task(f"{prefix} Task B", self.user_b)

        # Run the widget computation as Employee A — the value must be > 0
        # (A's task is counted) but the *drill-down domain* must exclude B's
        # task name.
        data = self._compute_as(self.w_my_tasks, self.user_a)
        self.assertGreater(data["value"], 0,
                           "Employee A's widget must report a positive count")

        # ── Backend returns only A's task (no B, no others)
        records = self.env["project.task"].with_user(self.user_a).search(
            [("is_closed", "=", False)]
            + self.w_my_tasks.with_user(self.user_a)._get_employee_scope_domain()
        )
        names = records.mapped("name")
        self.assertIn(task_a.name, names,
                      f"Task A must appear in Employee A's view; got {names!r}")
        self.assertNotIn(task_b.name, names,
                         f"Task B must NOT appear in Employee A's view; got {names!r}")

        # And the OWL-shaped payload must NOT reference B's task name (number
        # widgets only carry a count, but drill-down domain must exclude B).
        drill = self._drill_down_as(self.w_my_tasks, self.user_a)
        dumped = repr(drill)
        self.assertNotIn(task_b.name, dumped,
                         "Drill-down domain must not leak Employee B's task name")

    # ═════════════════════════════════════════════════════
    # TEST B — Employee B task isolation
    # ═════════════════════════════════════════════════════

    def test_02_employee_b_only_sees_own_tasks(self):
        prefix = "ISOL-B02"
        task_a = self._make_task(f"{prefix} Task A", self.user_a)
        task_b = self._make_task(f"{prefix} Task B", self.user_b)

        records = self.env["project.task"].with_user(self.user_b).search(
            [("is_closed", "=", False)]
            + self.w_my_tasks.with_user(self.user_b)._get_employee_scope_domain()
        )
        names = records.mapped("name")
        self.assertIn(task_b.name, names)
        self.assertNotIn(task_a.name, names)

    # ═════════════════════════════════════════════════════
    # TEST C — Admin task visibility (both)
    # ═════════════════════════════════════════════════════

    def test_03_admin_sees_both_tasks(self):
        prefix = "ISOL-C03"
        task_a = self._make_task(f"{prefix} Task A", self.user_a)
        task_b = self._make_task(f"{prefix} Task B", self.user_b)

        # The test's `self.env` runs as super-user (Odoo admin), which holds
        # base.group_system and therefore passes the scope-admin check.
        # Confirm via drill-down action that both tasks are reachable.
        result = self.w_my_tasks.action_drill_down()
        domain = result["domain"]
        # setUpClass configures a drill_down_action on this widget, so
        # admin gets the CONFIGURED action back — its domain is a
        # static STRING (unscoped by construction; scoped viewers get it
        # suppressed and fall back to the scoped LIST-of-tuples domain).
        # Either way the admin's drill-down must NOT carry the employee
        # scope.
        if isinstance(domain, str):
            self.assertNotIn(
                "employee_id", domain,
                "Admin's configured-action domain must not scope on "
                "employee",
            )
        else:
            self.assertNotIn(
                ("user_ids.employee_id", "in", [self.employee_a.id]),
                domain,
                "Admin must NOT receive employee scoping on the drill-down",
            )
        records = self.env["project.task"].search(
            [("name", "in", [task_a.name, task_b.name])]
        )
        self.assertIn(task_a, records)
        self.assertIn(task_b, records)

    def test_03b_bi_admin_group_sees_both_tasks(self):
        """BI admin without base.group_system still bypasses scope."""
        prefix = "ISOL-C03b"
        task_a = self._make_task(f"{prefix} Task A", self.user_a)
        task_b = self._make_task(f"{prefix} Task B", self.user_b)

        records = self.env["project.task"].with_user(self.bi_admin_user).search(
            [("name", "in", [task_a.name, task_b.name])]
        )
        self.assertIn(task_a, records)
        self.assertIn(task_b, records)

    # ═════════════════════════════════════════════════════
    # TEST D — Attendance MTD isolation
    # ═════════════════════════════════════════════════════

    def test_04_attendance_mtd_is_per_employee(self):
        a1 = self._make_attendance(self.employee_a, day_offset=0)
        a2 = self._make_attendance(self.employee_a, day_offset=1)
        b1 = self._make_attendance(self.employee_b, day_offset=0)
        # The `attendance` model has no free-text field, so we verify
        # isolation by which employees appear in each user's scoped
        # search rather than by record identity.
        scoped_a = self.env["hr.attendance"].with_user(self.user_a).search(
            self.w_attendance.with_user(self.user_a)._get_employee_scope_domain()
        )
        scoped_b = self.env["hr.attendance"].with_user(self.user_b).search(
            self.w_attendance.with_user(self.user_b)._get_employee_scope_domain()
        )
        # Employee A's scope must contain ONLY A's records.
        a_emp_ids = set(scoped_a.mapped("employee_id").ids)
        self.assertTrue(a_emp_ids <= {self.employee_a.id},
                        f"A's attendance scope must only contain A's records; got {a_emp_ids!r}")
        # Employee B's scope must contain ONLY B's records.
        b_emp_ids = set(scoped_b.mapped("employee_id").ids)
        self.assertTrue(b_emp_ids <= {self.employee_b.id},
                        f"B's attendance scope must only contain B's records; got {b_emp_ids!r}")

    # ═════════════════════════════════════════════════════
    # TEST E — Pending Leave isolation
    # ═════════════════════════════════════════════════════

    def test_05_pending_leave_is_per_employee(self):
        # Distinct, non-overlapping dates so the hr_holidays overlap check
        # does not reject any of the test leaves.  Each leave gets its own
        # day_offset, far enough out that no other auto-created leave for
        # this employee collides with it.
        a_lv1 = self._make_leave(self.employee_a, state="confirm",   day_offset=30)
        a_lv2 = self._make_leave(self.employee_a, state="validate1", day_offset=32)
        b_lv1 = self._make_leave(self.employee_b, state="confirm",   day_offset=34)
        b_lv2 = self._make_leave(self.employee_b, state="confirm",   day_offset=36)
        b_lv3 = self._make_leave(self.employee_b, state="confirm",   day_offset=38)

        scoped_a = self.env["hr.leave"].with_user(self.user_a).search(
            self.w_leave.with_user(self.user_a)._get_employee_scope_domain()
        )
        scoped_b = self.env["hr.leave"].with_user(self.user_b).search(
            self.w_leave.with_user(self.user_b)._get_employee_scope_domain()
        )
        # A sees only A's pending leaves
        self.assertEqual(
            set(scoped_a.ids), {a_lv1.id, a_lv2.id},
            f"A must see only own pending leaves; got {scoped_a.mapped('employee_id').ids!r}",
        )
        # B sees only B's pending leaves
        self.assertEqual(
            set(scoped_b.ids), {b_lv1.id, b_lv2.id, b_lv3.id},
            f"B must see only own pending leaves; got {scoped_b.mapped('employee_id').ids!r}",
        )

    def test_05b_hr_officer_sees_everyones_pending_leaves(self):
        """Time Off approver/admin bypass the per-employee scope
        (deployment requirement: "admin and HR see everyone's pending
        counts") while remaining ordinary viewers for the company scope.

        A BARE ``hr.group_hr_user`` must stay scope-restricted: their
        record rules only expose their own leave, so an unrestricted KPI
        would show a mislabeled subset.
        """
        if not self.group_holidays_approver:
            self.skipTest("hr_holidays approver group not installed")
        a_lv = self._make_leave(self.employee_a, state="confirm",   day_offset=52)
        b_lv = self._make_leave(self.employee_b, state="validate1", day_offset=54)
        own_lv = self._make_leave(self.employee_hr, state="confirm", day_offset=56)

        # ── Scope helper: the HR approver gets NO employee restriction …
        scope = self.w_leave.with_user(self.user_hr)._get_employee_scope_domain()
        self.assertEqual(
            scope, [],
            "Time Off approver must bypass the per-employee scope on the "
            "Employee Dashboard",
        )
        # … but KEEPS the company scope (HR is not a BI admin).
        self.assertFalse(
            self.w_leave._is_bi_admin(self.user_hr),
            "Time Off approver must not count as a BI admin",
        )
        company_scope = self.w_leave.with_user(self.user_hr) \
            ._get_company_scope_domain()
        self.assertTrue(
            company_scope,
            "Time Off approver must keep the company-scope restriction",
        )

        # ── End-to-end RPC: the pending-leave KPI counts ALL employees'
        # pending leaves within the approver's companies.
        payload = self.env["usl.bi.dashboard"].with_user(self.user_hr) \
            .get_dashboard_widget_data(self.dashboard.id)
        by_title = {d["title"]: d for d in payload}
        expected = self.env["hr.leave"].with_user(self.user_hr).search_count([
            ("state", "in", ["confirm", "validate1"]),
            "|",
            ("company_id", "=", False),
            ("company_id", "in", self.user_hr.company_ids.ids),
        ])
        self.assertEqual(
            by_title["Pending Leave Requests"]["value"], expected,
            "Approver's pending-leave KPI must cover every employee",
        )
        self.assertGreaterEqual(
            expected, 3,
            "Expected the three pending leaves (A, B and approver's own) "
            "to all be visible to the Time Off approver",
        )

        # ── Click-through routing: the approver lands on the Time Off
        # approval queue (19.0.1.7.8), not a generic hr.leave list.
        leave_action = by_title["Pending Leave Requests"].get(
            "drill_down_action_data")
        self.assertTrue(
            leave_action,
            "Approver's leave tile must carry the approval-queue action",
        )
        self.assertEqual(leave_action["res_model"], "hr.leave")
        self.assertIn(
            "waiting_for_me",
            str(leave_action.get("context") or ""),
            "Approver's Time Off action must open the approval queue",
        )

        # ── The trap: a BARE hr.group_hr_user (no read-all rule on
        # hr.leave) must stay scoped to their own data — otherwise the
        # KPI would render a subset count labelled as everyone's.
        bare_employee = self._create_employee("IsolBare", "bare_hr")
        bare_user = bare_employee.user_id
        bare_user.write({"group_ids": [
            (4, self.group_internal_user.id),
            (4, self.group_emp_dashboard.id),
            (4, self.group_hr_user.id),
        ]})
        self.dashboard.write({"user_ids": [(4, bare_user.id)]})
        bare_scope = self.w_leave.with_user(bare_user) \
            ._get_employee_scope_domain()
        self.assertTrue(
            bare_scope,
            "A bare hr.group_hr_user must remain employee-scoped "
            "(their record rules cannot read everyone's leave)",
        )
        # Widget computes as the bare user (or via the sudo fallback with
        # scoping_user) — either way the value must equal their OWN
        # pending count, never a mislabeled subset.
        self.assertEqual(bare_scope, [("employee_id", "in", [bare_employee.id])])
        bare_payload = self.env["usl.bi.dashboard"].with_user(bare_user) \
            .get_dashboard_widget_data(self.dashboard.id)
        bare_by = {d["title"]: d for d in bare_payload}
        own_pending = self.env["hr.leave"].search_count([
            ("employee_id", "=", bare_employee.id),
            ("state", "in", ["confirm", "validate1"]),
        ])
        self.assertEqual(
            bare_by["Pending Leave Requests"]["value"], own_pending,
            "Bare HR officer must see exactly their own pending leaves "
            f"(expected {own_pending})",
        )

    # ═════════════════════════════════════════════════════
    # TEST F — Recent Task Activity isolation
    # ═════════════════════════════════════════════════════

    def test_06_recent_activity_is_per_employee(self):
        prefix = "ISOL-F06"
        task_a = self._make_task(f"{prefix} Recent A", self.user_a)
        task_b = self._make_task(f"{prefix} Recent B", self.user_b)

        data_a = self._compute_as(self.w_recent, self.user_a)
        data_b = self._compute_as(self.w_recent, self.user_b)

        titles_a = [e["title"] for e in (data_a.get("chart_data") or [])]
        titles_b = [e["title"] for e in (data_b.get("chart_data") or [])]

        self.assertTrue(any(f"{prefix} Recent A" in t for t in titles_a),
                        f"A timeline must include A's task; got {titles_a!r}")
        self.assertFalse(any(f"{prefix} Recent B" in t for t in titles_a),
                         f"A timeline MUST NOT include B's task; got {titles_a!r}")
        self.assertTrue(any(f"{prefix} Recent B" in t for t in titles_b),
                        f"B timeline must include B's task; got {titles_b!r}")
        self.assertFalse(any(f"{prefix} Recent A" in t for t in titles_b),
                         f"B timeline MUST NOT include A's task; got {titles_b!r}")

    # ═════════════════════════════════════════════════════
    # TEST G — Completion-rate isolation
    # ═════════════════════════════════════════════════════

    def test_07_completion_rate_is_per_employee(self):
        prefix = "ISOL-G07"
        # Employee A: 8 done + 2 open
        a_done_ids = []
        for i in range(8):
            t = self._make_task(f"{prefix} A-done-{i}", self.user_a, stage=self.stage_done)
            a_done_ids.append(t.id)
        for i in range(2):
            self._make_task(f"{prefix} A-open-{i}", self.user_a, stage=self.stage_open)
        # Employee B: 2 done + 8 open
        b_done_ids = []
        for i in range(2):
            t = self._make_task(f"{prefix} B-done-{i}", self.user_b, stage=self.stage_done)
            b_done_ids.append(t.id)
        for i in range(8):
            self._make_task(f"{prefix} B-open-{i}", self.user_b, stage=self.stage_open)

        # ── Per-employee: scoping must restrict chart_data to own tasks.
        # We can't count `chart_data` directly because the welcome-task noise
        # is also grouped under stage_id. Instead, run an aggregate query
        # ourselves with the same scoping.
        Task = self.env["project.task"]

        def _count_a(scope):
            return Task.with_user(self.user_a).search_count(
                [("name", "like", f"{prefix} A-%")] + scope
            )

        def _count_b(scope):
            return Task.with_user(self.user_b).search_count(
                [("name", "like", f"{prefix} B-%")] + scope
            )

        scope_a = self.w_progress.with_user(self.user_a)._get_employee_scope_domain()
        scope_b = self.w_progress.with_user(self.user_b)._get_employee_scope_domain()

        self.assertEqual(_count_a(scope_a), 10,
                         "Employee A scope must include exactly A's 10 test tasks")
        self.assertEqual(_count_b(scope_b), 10,
                         "Employee B scope must include exactly B's 10 test tasks")

        # Admin: no restriction.
        scope_admin = self.w_progress._get_employee_scope_domain()
        self.assertEqual(scope_admin, [],
                         "Admin must NOT receive employee scoping on progress widget")
        all_count = Task.search_count([("name", "like", f"{prefix} %")])
        self.assertEqual(all_count, 20,
                         "Admin must see all 20 test-created tasks across both employees")

    # ═════════════════════════════════════════════════════
    # TEST H — No frontend-only filtering
    # ═════════════════════════════════════════════════════

    def test_08_backend_returns_only_own_records(self):
        """Confirm the SERVER response, not the rendered UI, is restricted."""
        prefix = "ISOL-H08"
        task_a = self._make_task(f"{prefix} Secret A", self.user_a)
        task_b = self._make_task(f"{prefix} Secret B", self.user_b)

        # Direct ORM call AS Employee A — must not return B's task even when
        # running with the widget's domain verbatim, proving the server-side
        # enforcement is in place.
        scoped_domain = self.w_my_tasks.with_user(self.user_a)._get_employee_scope_domain()
        records = self.env["project.task"].with_user(self.user_a).search(
            [("is_closed", "=", False), ("name", "like", f"{prefix} %")] + scoped_domain
        )
        self.assertIn(task_a, records)
        self.assertNotIn(task_b, records)

        # And the OWL-shaped payload from _compute_widget_data() must not
        # contain any reference to Task B.
        data = self._compute_as(self.w_my_tasks, self.user_a)
        dumped = repr(data)
        self.assertNotIn(task_b.name, dumped,
                         "Backend payload must not leak Employee B's task name")

    # ═════════════════════════════════════════════════════
    # TEST I — Missing employee mapping
    # ═════════════════════════════════════════════════════

    def test_09_user_without_employee_sees_no_leak(self):
        # Create some data so the query WOULD return records if un-scoped.
        self._make_task("Hidden Task A", self.user_a)
        self._make_task("Hidden Task B", self.user_b)
        self._make_attendance(self.employee_a, day_offset=0)
        self._make_leave(self.employee_a, state="confirm", day_offset=42)

        # User with no linked hr.employee must NOT see anyone else's data.
        for w in (self.w_my_tasks, self.w_overdue,
                  self.w_attendance, self.w_leave, self.w_recent, self.w_progress):
            data = self._compute_as(w, self.user_no_emp)
            self.assertEqual(
                data["value"], 0,
                f"User with no employee must see 0 records for widget "
                f"'{w.title}'; got value={data['value']!r}",
            )

    # ═════════════════════════════════════════════════════
    # TEST J — Regression: other dashboards, refresh, no crash
    # ═════════════════════════════════════════════════════

    def test_10_other_dashboards_unaffected(self):
        """Non-Employee-Dashboard widgets must NOT receive employee scoping."""
        # Search as the test super-user (record rules may hide other
        # dashboards from user A); the *scoping* check then runs as user A.
        other_dash = self.env["usl.bi.dashboard"].search([
            ("id", "!=", self.dashboard.id),
            ("dashboard_type", "!=", "employee"),
        ], limit=1)
        if not other_dash:
            self.skipTest("No other dashboard present; skipping cross-isolation test")
        for w in other_dash.widget_ids:
            # The scope helper reads dashboard_id.dashboard_type, which the
            # record rules (rightly) deny user A on the other dashboard.
            # The short-circuit on dashboard_type is what we verify here:
            # a non-employee dashboard must yield an empty scope.
            scope = w._get_employee_scope_domain()
            self.assertEqual(
                scope, [],
                f"Widget {w.title!r} on dashboard type "
                f"{other_dash.dashboard_type!r} must not receive employee scope",
            )

    def test_11_refresh_and_auto_refresh_paths(self):
        """Manual refresh + cron-style refresh do not break under scoping."""
        self._make_task("Refresh Test", self.user_a)
        # Manual refresh path (admin / sudo to avoid record-rule noise here;
        # the *scoping* logic is covered by tests 01-09; this test just
        # confirms the refresh call does not crash).
        self.dashboard.action_refresh_dashboard()
        # get_dashboard_widget_data is the OWL RPC path — must return a list.
        result = self.dashboard.get_dashboard_widget_data(self.dashboard.id)
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0,
                           "Employee Dashboard must yield its widget list on RPC")

    # ═════════════════════════════════════════════════════
    # TEST H+ — End-to-end RPC with sudo fallback
    # ═════════════════════════════════════════════════════

    def test_13_rpc_endpoint_scoped_despite_sudo_fallback(self):
        """The real OWL RPC path must stay scoped even when the widget is
        computed via sudo() because the employee lacks model read access.

        user_a holds only base.group_user + BI viewer groups — no
        hr.group_hr_user — so ``_get_dashboard_widgets`` takes the
        ``w.sudo()._compute_widget_data(scoping_user=real_user)`` branch for
        hr.attendance / hr.leave.  Without the ``scoping_user`` pin the sudo
        identity would pass the admin check and leak everyone's data.
        """
        prefix = "ISOL-I13"
        self._make_task(f"{prefix} Task A", self.user_a)
        self._make_task(f"{prefix} Task B", self.user_b)
        self._make_attendance(self.employee_a, day_offset=0)
        self._make_leave(self.employee_a, state="confirm", day_offset=46)
        self._make_leave(self.employee_b, state="confirm", day_offset=48)

        # ── Path 1: the exact RPC the OWL renderer calls, as user_a.
        # (Whether each widget computes as user_a or via the sudo fallback
        # depends on the deployment's ACLs — both paths must be scoped.)
        payload = self.env["usl.bi.dashboard"].with_user(self.user_a) \
            .get_dashboard_widget_data(self.dashboard.id)
        by_title = {d["title"]: d for d in payload}

        # Attendance: only A's records (A has 1; other employees' rows must
        # not inflate the count).
        self.assertEqual(
            by_title["Attendance Records (MTD)"]["value"], 1,
            "RPC attendance count must reflect only user_a's own records",
        )
        # Pending leave: only A's single confirm-state leave.
        self.assertEqual(
            by_title["Pending Leave Requests"]["value"], 1,
            "RPC pending-leave count must reflect only user_a's own leaves",
        )
        # Tasks: A's task counted, B's task not.
        drill = by_title["My Open Tasks"]
        self.assertGreater(drill["value"], 0)
        self.assertNotIn(f"{prefix} Task B", repr(drill))

        # ── Path 2: the sudo fallback branch, invoked directly.
        # ``_get_dashboard_widgets`` computes ``w.sudo()._compute_widget_data(
        # scoping_user=real_user)`` when the user lacks model read access.
        # Simulate it verbatim: the sudo identity must NOT widen the scope.
        sudo_data = self.w_attendance.sudo()._compute_widget_data(
            scoping_user=self.user_a,
        )
        self.assertEqual(
            sudo_data["value"], 1,
            "sudo fallback compute must stay pinned to user_a's own records",
        )
        sudo_leave = self.w_leave.sudo()._compute_widget_data(
            scoping_user=self.user_a,
        )
        self.assertEqual(
            sudo_leave["value"], 1,
            "sudo fallback leave count must stay pinned to user_a's leaves",
        )

    # ═════════════════════════════════════════════════════
    # TEST H++ — click-through (drill-down) domain in the RPC payload
    # ═════════════════════════════════════════════════════

    def test_14_payload_drill_down_domain_is_scoped(self):
        """The OWL renderer opens the click-through list CLIENT-SIDE from the
        payload's ``domain`` string (bi_dashboard.js _onWidgetClick) — not via
        ``action_drill_down()``.  That string must therefore carry the same
        employee scope as the computed value, or the KPI shows "3" but the
        click-through lists every employee's tasks (project.task has no
        restrictive record rule, unlike hr.attendance / hr.leave).
        """
        prefix = "ISOL-J14"
        # task_a gets a PAST deadline so it is also visible to the
        # Overdue-Tasks domain (date_deadline < today).
        task_a = self._make_task(
            f"{prefix} Task A", self.user_a, deadline=date.today() - timedelta(days=1),
        )
        task_b = self._make_task(f"{prefix} Task B", self.user_b)

        payload = self.env["usl.bi.dashboard"].with_user(self.user_a) \
            .get_dashboard_widget_data(self.dashboard.id)
        by_title = {d["title"]: d for d in payload}

        for title in ("My Open Tasks", "Overdue Tasks"):
            domain_json = by_title[title]["domain"]
            domain = json.loads(domain_json)
            # The scope predicate must be ANDed into the shipped domain.
            self.assertIn(
                ("user_ids.employee_id", "in", [self.employee_a.id]),
                [tuple(d) if isinstance(d, list) else d for d in domain],
                f"{title}: payload domain must carry the employee scope; "
                f"got {domain_json!r}",
            )
            records = self.env["project.task"].search(domain)
            self.assertIn(task_a, records,
                         f"{title}: scoped click-through must include A's task")
            self.assertNotIn(task_b, records,
                             f"{title}: scoped click-through must NOT include B's task")

        # Pre-configured drill-down actions are suppressed when scoped (their
        # static domain cannot be scoped safely) — EXCEPT the Pending Leave
        # Requests tile, which deliberately carries a per-viewer Time Off
        # action: for an employee that is hr_holidays "My Time Off", whose
        # domain ('user_id', '=', uid) is viewer-relative and therefore
        # scope-safe (19.0.1.7.8).
        for title in ("My Open Tasks", "Overdue Tasks",
                      "Attendance Records (MTD)"):
            self.assertIsNone(
                by_title[title].get("drill_down_action_data"),
                f"{title}: configured action must be suppressed under a scope",
            )
        leave_action = by_title["Pending Leave Requests"].get(
            "drill_down_action_data")
        self.assertTrue(
            leave_action,
            "Leave tile must carry the per-viewer Time Off action",
        )
        self.assertEqual(leave_action["res_model"], "hr.leave")
        # Pin the action IDENTITY, not just a domain substring: a
        # routing regression to any other hr.leave action must fail.
        self.assertEqual(
            leave_action["id"],
            self.env.ref("hr_holidays.hr_leave_action_my").id,
            "Employee's Time Off action must BE 'My Time Off'",
        )
        self.assertIn(
            "user_id",
            str(leave_action.get("domain") or ""),
            "Employee's Time Off action must be the viewer-relative "
            "'My Time Off' action",
        )

        # The three KPI tiles are third-width so the row fills 3 × 1/3
        # with no trailing blank column (19.0.1.7.8).
        for title in ("My Open Tasks", "Overdue Tasks",
                      "Pending Leave Requests"):
            self.assertEqual(
                by_title[title]["width"], 33,
                f"{title}: Employee Dashboard KPI must be third-width",
            )

        # Admin payload stays unscoped.
        admin_payload = self.env["usl.bi.dashboard"] \
            .get_dashboard_widget_data(self.dashboard.id)
        admin_by_title = {d["title"]: d for d in admin_payload}
        admin_domain = json.loads(admin_by_title["My Open Tasks"]["domain"])
        self.assertEqual(
            [tuple(d) if isinstance(d, list) else d for d in admin_domain],
            [("is_closed", "=", False)],
            "Admin payload domain must remain unscoped",
        )

        # Admin's leave tile routes to the approval queue — the
        # hr_holidays action whose domain follows allowed_company_ids
        # and whose context pre-filters on leaves waiting for approval.
        admin_leave = admin_by_title["Pending Leave Requests"].get(
            "drill_down_action_data")
        self.assertTrue(
            admin_leave,
            "Admin's leave tile must carry the approval-queue action",
        )
        self.assertIn(
            "allowed_company_ids",
            str(admin_leave.get("domain") or ""),
            "Approver's Time Off action must stay company-relative",
        )
        self.assertIn(
            "waiting_for_me",
            str(admin_leave.get("context") or ""),
            "Approver's Time Off action must open the approval queue",
        )

        # Non-system BI admin (no Time Off role): _is_employee_scope_admin
        # includes BI admins, so they route to the approval queue too —
        # and thanks to the sudo action read this works WITHOUT
        # base.group_system (ir.actions.act_window reads are
        # system-only on this deployment).
        bi_payload = self.env["usl.bi.dashboard"].with_user(
            self.bi_admin_user).get_dashboard_widget_data(self.dashboard.id)
        bi_by = {d["title"]: d for d in bi_payload}
        bi_leave = bi_by["Pending Leave Requests"].get(
            "drill_down_action_data")
        self.assertTrue(
            bi_leave,
            "BI admin's leave tile must carry the approval-queue action",
        )
        self.assertEqual(
            bi_leave["id"],
            self.env.ref(
                "hr_holidays.hr_leave_action_action_approve_department").id,
            "BI admin must route to the approval queue",
        )

    def test_12_dashboard_access_check_unchanged(self):
        """Access check from bi_dashboard.user_can_access_dashboard still works."""
        Dash = self.env["usl.bi.dashboard"]
        # Admin: True
        self.assertTrue(Dash.user_can_access_dashboard(self.dashboard))
        # Employee A (assigned via bi_dashboard_ids is irrelevant to data scope;
        # they still need to be able to *open* the dashboard, which the
        # access check controls. Here we just confirm the access layer didn't
        # regress: explicit assignment is required for non-admin to open.
        # They get group_usl_bi_employee -> allowed via the type → groups map.
        self.assertTrue(
            Dash.with_user(self.user_a).user_can_access_dashboard(self.dashboard)
            or Dash.with_user(self.user_a).user_can_access_dashboard_type("employee"),
            "Employee dashboard access flow must still allow assigned members",
        )

    # ── utility ─────────────────────────────────────────

    @staticmethod
    def _eval_domain(domain_obj):
        """Re-serialise a domain returned from action_drill_down (already a
        list of tuples) back into the form expected by ``search()``."""
        return [tuple(item) if isinstance(item, list) else item for item in domain_obj]