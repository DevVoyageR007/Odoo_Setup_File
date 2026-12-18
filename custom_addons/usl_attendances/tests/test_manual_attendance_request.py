"""Manual Attendance Request tests — ported from usl_manual_attendance.

Adaptations when porting:
  - dates are built from ``date.today()`` (the originals hard-coded
    2026-07-30, which silently broke the "updates existing attendance"
    test on every later day);
  - notifications now go through Odoo's native mail infrastructure —
    asserted via the generated ``user_notification`` messages;
  - new deny-tier coverage: members of
    ``usl_attendances.group_attendance_no_access`` cannot use manual
    attendance at all.
"""

from datetime import datetime, timedelta, date

from odoo.tests import common, tagged
from odoo.exceptions import AccessError, UserError, ValidationError


@tagged("post_install", "-at_install", "usl_manual_attendance")
class TestManualAttendanceRequest(common.TransactionCase):
    """Full workflow test suite for manual attendance requests."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()

        cls._counter = 0

        def _user(name, login, groups):
            cls._counter += 1
            return cls.env["res.users"].with_context(
                no_reset_password=True,
            ).create({
                "name": name,
                "login": f"{login}_{type(cls).__name__}_{cls._counter}",
                "email": f"{login}_{cls._counter}@example.com",
                "group_ids": [(6, 0, groups.ids)],
            })

        group_user = cls.env.ref("base.group_user")
        group_officer = cls.env.ref("hr_attendance.group_hr_attendance_officer")

        cls.hr_officer = _user("HR Officer Test", "hr_officer",
                               group_user + group_officer)
        cls.employee_user = _user("Employee Test", "employee", group_user)
        cls.admin_user = cls.env.ref("base.user_admin")

        cls.employee = cls.env["hr.employee"].create({
            "name": "Test Employee",
            "user_id": cls.employee_user.id,
        })
        cls.employee2 = cls.env["hr.employee"].create({
            "name": "Another Employee",
            "user_id": cls.hr_officer.id,
        })

        cls.today = date.today()
        cls.tomorrow = cls.today + timedelta(days=1)

    def _today_at(self, hour, minute=0):
        return datetime.combine(self.today, datetime.min.time()).replace(
            hour=hour, minute=minute,
        )

    def _request_vals(self, check_in=None, check_out=None, **kwargs):
        return {
            "employee_id": self.employee.id,
            "date": self.today,
            "check_in": check_in or self._today_at(9),
            "check_out": check_out or self._today_at(18),
            "reason": "Remote work — no biometric device available.",
            **kwargs,
        }

    # ════════════════════════════════════════════════════════════════════
    # Model creation
    # ════════════════════════════════════════════════════════════════════

    def test_01_create_request_as_employee(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        self.assertEqual(request.state, "draft")
        self.assertEqual(request.employee_id, self.employee)
        self.assertEqual(request.user_id, self.employee_user)
        self.assertEqual(request.date, self.today)

    def test_02_create_request_auto_resolves_employee(self):
        vals = self._request_vals()
        vals.pop("employee_id")
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(vals)
        self.assertEqual(request.employee_id, self.employee)

    def test_03_display_name(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        self.assertIn(self.employee.name, request.display_name)
        self.assertIn(str(self.today), request.display_name)

    # ════════════════════════════════════════════════════════════════════
    # Validation constraints
    # ════════════════════════════════════════════════════════════════════

    def test_04_check_out_before_check_in(self):
        with self.assertRaises(ValidationError):
            self.env["manual.attendance.request"].with_user(
                self.employee_user
            ).create(self._request_vals(
                check_in=self._today_at(18),
                check_out=self._today_at(9),
            ))

    def test_05_duplicate_submission(self):
        req1 = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        req1.action_submit()

        req2 = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals(
            check_in=self._today_at(8), check_out=self._today_at(17),
            reason="Duplicate.",
        ))
        with self.assertRaises(ValidationError):
            req2.action_submit()

    def test_06_inactive_employee(self):
        self.employee.active = False
        with self.assertRaises(ValidationError):
            self.env["manual.attendance.request"].with_user(
                self.employee_user
            ).create(self._request_vals())
        self.employee.active = True

    def test_07_submit_with_all_fields(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()
        self.assertEqual(request.state, "submitted")

    # ════════════════════════════════════════════════════════════════════
    # State transitions
    # ════════════════════════════════════════════════════════════════════

    def test_08_full_approval_workflow(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        self.assertEqual(request.state, "draft")

        request.action_submit()
        self.assertEqual(request.state, "submitted")

        request.with_user(self.hr_officer).action_approve()
        self.assertEqual(request.state, "approved")
        self.assertEqual(request.reviewer_id, self.hr_officer)
        self.assertTrue(request.reviewed_date)
        self.assertTrue(request.attendance_id)
        self.assertEqual(request.attendance_id.employee_id, self.employee)

    def test_09_full_rejection_workflow(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()

        request.with_user(self.hr_officer).action_reject()
        self.assertEqual(request.state, "rejected")
        self.assertEqual(request.reviewer_id, self.hr_officer)
        self.assertTrue(request.reviewed_date)
        self.assertFalse(request.attendance_id)

    def test_10_reset_to_draft(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()
        request.with_user(self.hr_officer).action_reject()

        request.with_user(self.employee_user).action_reset_to_draft()
        self.assertEqual(request.state, "draft")
        self.assertFalse(request.reviewer_id)
        self.assertFalse(request.review_remarks)
        self.assertFalse(request.reviewed_date)
        self.assertFalse(request.attendance_id)

    def test_11_cannot_approve_non_submitted(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        with self.assertRaises(UserError):
            request.with_user(self.hr_officer).action_approve()

    def test_12_cannot_reject_non_submitted(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        with self.assertRaises(UserError):
            request.with_user(self.hr_officer).action_reject()

    # ════════════════════════════════════════════════════════════════════
    # Attendance record creation on approval
    # ════════════════════════════════════════════════════════════════════

    def test_13_approval_creates_attendance_record(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals(
            check_in=self._today_at(8, 30), check_out=self._today_at(17, 45),
        ))
        request.action_submit()
        request.with_user(self.hr_officer).action_approve()

        attendance = request.attendance_id
        self.assertTrue(attendance)
        self.assertEqual(attendance.employee_id, self.employee)
        self.assertEqual(
            attendance.check_in.strftime("%Y-%m-%d %H:%M"),
            self._today_at(8, 30).strftime("%Y-%m-%d %H:%M"),
        )

    def test_14_approval_updates_existing_attendance(self):
        # An attendance record already exists for TODAY (not a hard-coded
        # date — the original test broke the day after it was written).
        existing = self.env["hr.attendance"].sudo().create({
            "employee_id": self.employee.id,
            "check_in": self._today_at(12),
            "check_out": self._today_at(13),
        })

        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals(
            check_in=self._today_at(8),   # earlier
            check_out=self._today_at(18),  # later
            reason="Full day correction.",
        ))
        request.action_submit()
        request.with_user(self.hr_officer).action_approve()

        self.assertEqual(request.attendance_id, existing)

    # ════════════════════════════════════════════════════════════════════
    # Security
    # ════════════════════════════════════════════════════════════════════

    def test_15_employee_sees_only_own_requests(self):
        req1 = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals(reason="My request."))

        req2 = self.env["manual.attendance.request"].with_user(
            self.hr_officer
        ).create({
            "employee_id": self.employee2.id,
            "date": self.tomorrow,
            "check_in": self._today_at(9),
            "check_out": self._today_at(18),
            "reason": "Other request.",
        })

        own_requests = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).search([])
        self.assertIn(req1, own_requests)
        self.assertNotIn(req2, own_requests)

    def test_16_hr_officer_sees_all_requests(self):
        req1 = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        req2 = self.env["manual.attendance.request"].with_user(
            self.hr_officer
        ).create({
            "employee_id": self.employee2.id,
            "date": self.tomorrow,
            "check_in": self._today_at(9),
            "check_out": self._today_at(18),
            "reason": "Emp 2 request.",
        })

        all_requests = self.env["manual.attendance.request"].with_user(
            self.hr_officer
        ).search([])
        self.assertIn(req1, all_requests)
        self.assertIn(req2, all_requests)

    def test_17_non_hr_cannot_approve(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()

        with self.assertRaises(UserError):
            request.with_user(self.employee_user).action_approve()

    def test_18_employee_cannot_request_for_another_employee(self):
        # The record rule on manual.attendance.request restricts creates
        # to the caller's own employee.
        with self.assertRaises(AccessError):
            self.env["manual.attendance.request"].with_user(
                self.employee_user
            ).create({
                "employee_id": self.employee2.id,
                "date": self.today,
                "check_in": self._today_at(9),
                "check_out": self._today_at(18),
                "reason": "Trying to request for someone else.",
            })

    # ════════════════════════════════════════════════════════════════════
    # Deny tier ("No Attendance Access")
    # ════════════════════════════════════════════════════════════════════

    def test_19_deny_tier_cannot_create(self):
        group_user = self.env.ref("base.group_user")
        deny = self.env.ref("usl_attendances.group_attendance_no_access")
        user = self.env["res.users"].with_context(
            no_reset_password=True,
        ).create({
            "name": "Denied User",
            "login": f"denied_manual_{type(self).__name__}_{self._counter}",
            "email": f"denied_{self._counter}@example.com",
            "group_ids": [(6, 0, (group_user + deny).ids)],
        })
        emp = self.env["hr.employee"].create({
            "name": "Denied Employee",
            "user_id": user.id,
        })
        with self.assertRaises(AccessError):
            self.env["manual.attendance.request"].with_user(user).create({
                "employee_id": emp.id,
                "date": self.today,
                "check_in": self._today_at(9),
                "check_out": self._today_at(18),
                "reason": "Should be blocked.",
            })

    # ════════════════════════════════════════════════════════════════════
    # Native notifications (replaces usl_notification)
    # ════════════════════════════════════════════════════════════════════

    def _user_notifications(self, request):
        # mail.thread's ``message_ids`` deliberately EXCLUDES
        # user_notification messages (see mail_thread.py field domain),
        # so query mail.message directly.
        return self.env["mail.message"].search([
            ("model", "=", "manual.attendance.request"),
            ("res_id", "=", request.id),
            ("message_type", "=", "user_notification"),
        ])

    def test_20_submit_notifies_hr_via_native_mail(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()

        notified = self._user_notifications(request)
        self.assertTrue(
            notified,
            "Submitting must produce native user notifications to HR.",
        )
        partners = notified.mapped("notification_ids.res_partner_id")
        self.assertIn(self.hr_officer.partner_id, partners)

    def test_21_approval_notifies_employee_via_native_mail(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()
        request.with_user(self.hr_officer).action_approve()

        notified = self._user_notifications(request)
        partners = notified.mapped("notification_ids.res_partner_id")
        self.assertIn(self.employee_user.partner_id, partners)

    # ════════════════════════════════════════════════════════════════════
    # Menus
    # ════════════════════════════════════════════════════════════════════

    def test_22_menu_visibility_matrix(self):
        menu_emp = self.env.ref("usl_attendances.menu_manual_attendance_employee")
        menu_hr = self.env.ref("usl_attendances.menu_manual_attendance_hr")
        deny = self.env.ref("usl_attendances.group_attendance_no_access")
        group_user = self.env.ref("base.group_user")

        self._counter += 1
        denied = self.env["res.users"].with_context(
            no_reset_password=True,
        ).create({
            "name": "Denied Menu User",
            "login": f"denied_menu_{type(self).__name__}_{self._counter}",
            "email": f"denied_menu_{self._counter}@example.com",
            "group_ids": [(6, 0, (group_user + deny).ids)],
        })

        def visible(user):
            return set(
                self.env["ir.ui.menu"].with_user(user)._visible_menu_ids()
            )

        # Employee tier: own requests menu, not the HR queue.
        self.assertIn(menu_emp.id, visible(self.employee_user))
        self.assertNotIn(menu_hr.id, visible(self.employee_user))
        # Officer tier: both.
        self.assertIn(menu_emp.id, visible(self.hr_officer))
        self.assertIn(menu_hr.id, visible(self.hr_officer))
        # Deny tier: neither.
        self.assertNotIn(menu_emp.id, visible(denied))
        self.assertNotIn(menu_hr.id, visible(denied))

    # ════════════════════════════════════════════════════════════════════
    # Self-only requests + locked-down state machine (v19.0.1.6.0)
    # ════════════════════════════════════════════════════════════════════

    def test_23_employee_cannot_inject_state_on_create(self):
        with self.assertRaises(AccessError):
            self.env["manual.attendance.request"].with_user(
                self.employee_user
            ).create(self._request_vals(state="approved"))

    def test_24_employee_cannot_change_employee_on_write(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        with self.assertRaises(AccessError):
            request.with_user(self.employee_user).write({
                "employee_id": self.employee2.id,
            })

    def test_25_state_write_routed_through_workflow(self):
        """Kanban-style state-only writes run the FULL workflow logic:
        dragging a card to Approved must approve properly and create the
        attendance record — never a raw state flip."""
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        # Drag draft → Submitted: routes to action_submit.
        request.with_user(self.employee_user).write({"state": "submitted"})
        self.assertEqual(request.state, "submitted")

        # Skipping the queue (draft → approved) is impossible: the routed
        # action_approve rejects a non-submitted record.
        request2 = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals(
            reason="Draft stays.", check_in=self._today_at(10),
            check_out=self._today_at(16),
        ))
        with self.assertRaises(UserError):
            request2.with_user(self.hr_officer).write({"state": "approved"})
        self.assertEqual(request2.state, "draft")

        # Drag submitted → Approved: routes to action_approve → the
        # attendance record is created and the reviewer is recorded.
        request.with_user(self.hr_officer).write({"state": "approved"})
        self.assertEqual(request.state, "approved")
        self.assertEqual(request.reviewer_id, self.hr_officer)
        self.assertTrue(request.reviewed_date)
        self.assertTrue(request.attendance_id)
        self.assertEqual(request.attendance_id.employee_id, self.employee)

        # Employees cannot drag to Approved (permission check of the
        # routed action).  Different date to dodge the duplicate rule.
        tomorrow_at_9 = datetime.combine(
            self.tomorrow, datetime.min.time()).replace(hour=9)
        request3 = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals(
            reason="Employee drag.", date=self.tomorrow,
            check_in=tomorrow_at_9, check_out=tomorrow_at_9.replace(hour=18),
        ))
        with self.assertRaises(UserError):
            request3.with_user(self.employee_user).write(
                {"state": "approved"})
        self.assertEqual(request3.state, "draft")

        # Mixing the state with other fields in one write is rejected.
        with self.assertRaises(UserError):
            request.with_user(self.hr_officer).write({
                "state": "rejected", "review_remarks": "nope",
            })

    def test_26_settings_admin_approves_creates_attendance(self):
        # Production regression: a Settings admin (base.group_system but
        # NOT an attendance officer) could not see the Approve button and
        # flipped the statusbar instead — no attendance was recorded.
        system_admin = self.env["res.users"].with_context(
            no_reset_password=True,
        ).create({
            "name": "Settings Admin Test",
            "login": f"sys_admin_{type(self).__name__}_{self._counter}",
            "email": f"sys_admin_{self._counter}@example.com",
            "group_ids": [(6, 0, self.env.ref("base.group_system").ids)],
        })
        self.assertFalse(
            system_admin.has_group("hr_attendance.group_hr_attendance_officer")
        )
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()

        request.with_user(system_admin).action_approve()
        self.assertEqual(request.state, "approved")
        self.assertEqual(request.reviewer_id, system_admin)
        self.assertTrue(request.reviewed_date)
        attendance = request.attendance_id
        self.assertTrue(attendance)
        self.assertEqual(attendance.employee_id, self.employee)

    def test_27_form_view_locks_employee_and_statusbar(self):
        view = self.env.ref(
            "usl_attendances.view_manual_attendance_request_form")
        arch = view.arch
        # The statusbar must not be clickable.
        self.assertIn("'clickable': False", arch)
        # The Employee field is read-only for the self-service tier.
        self.assertIn('readonly="not can_manage_all_requests"', arch)
        # Approve/Reject buttons visible to officers AND settings admins.
        self.assertIn(
            'groups="hr_attendance.group_hr_attendance_officer,'
            'base.group_system"', arch,
        )

    def test_28_access_flags_by_tier(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        # Employee tier: cannot manage, own employee resolves via the
        # identity chain user → hr.employee.user_id.
        self.assertFalse(
            request.with_user(self.employee_user).can_manage_all_requests
        )
        self.assertEqual(
            request.with_user(self.employee_user).own_employee_id,
            self.employee,
        )
        # Officer tier: free employee picker.
        self.assertTrue(
            request.with_user(self.hr_officer).can_manage_all_requests
        )

    def test_29_reset_approved_request(self):
        request = self.env["manual.attendance.request"].with_user(
            self.employee_user
        ).create(self._request_vals())
        request.action_submit()
        request.with_user(self.hr_officer).action_approve()
        attendance = request.attendance_id
        self.assertTrue(attendance)

        # The employee cannot reset an approved request…
        with self.assertRaises(UserError):
            request.with_user(self.employee_user).action_reset_to_draft()
        # …but an officer can re-open it for correction.
        request.with_user(self.hr_officer).action_reset_to_draft()
        self.assertEqual(request.state, "draft")
        self.assertFalse(request.attendance_id)
        self.assertFalse(request.reviewer_id)
        # The attendance record itself is preserved (audit trail).
        self.assertTrue(attendance.exists())

    def test_30_repair_reopens_unreviewed_approved(self):
        # Simulate the pre-fix corruption: state flipped to approved
        # without action_approve (no reviewer / attendance).
        icp = self.env["ir.config_parameter"].sudo()
        icp.set_param("usl_attendances.manual_attendance_state_repaired", False)

        stuck = self.env["manual.attendance.request"].sudo().create(
            self._request_vals(reason="Statusbar flip.")
        )
        stuck.sudo().write({"state": "approved"})
        self.assertEqual(stuck.state, "approved")
        self.assertFalse(stuck.attendance_id)

        self.env["manual.attendance.request"]._repair_unreviewed_approved()
        self.assertEqual(stuck.state, "submitted")
        self.assertEqual(
            icp.get_param("usl_attendances.manual_attendance_state_repaired"),
            "1",
        )

        # A second run is a guarded no-op: a new stuck record stays.
        # (Different date — the duplicate-request constraint would
        # otherwise reject a second approved request for today.)
        tomorrow_at_9 = datetime.combine(
            self.tomorrow, datetime.min.time()).replace(hour=9)
        stuck2 = self.env["manual.attendance.request"].sudo().create(
            self._request_vals(
                reason="After guard.",
                date=self.tomorrow,
                check_in=tomorrow_at_9,
                check_out=tomorrow_at_9.replace(hour=18),
            )
        )
        stuck2.sudo().write({"state": "approved"})
        self.env["manual.attendance.request"]._repair_unreviewed_approved()
        self.assertEqual(stuck2.state, "approved")
