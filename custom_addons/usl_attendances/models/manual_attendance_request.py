"""Manual Attendance Request — employee self-service with HR approval workflow.

Employees submit a request when they cannot punch via biometric.
HR Officers / Administrators approve or reject.  On approval the
corresponding ``hr.attendance`` record is created (or updated) and
the existing bus-service infrastructure pushes a real-time refresh
to all connected dashboards — no manual intervention required.

State machine::

    draft ──► submitted ──► approved ──► [auto: attendance record created]
                   │
                   └──────► rejected

Architecture notes:
    - Inherits ``mail.thread`` for chatter / audit trail and
      ``mail.activity.mixin`` for actionable notifications.
    - Uses Odoo's native ``message_post`` + ``activity_schedule`` for
      in-app notifications (not a custom notification service).
    - Attendance record creation delegates to ``hr.attendance.create()``
      which triggers the existing bus-service → dashboard refresh chain
      in ``usl_attendances``.
    - Overlap detection reuses the day-based engine's ``_find_today_attendance``
      logic: one record per employee per calendar date.
"""

import logging
from datetime import datetime, timedelta

from odoo import api, fields, models, _
from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tools import format_datetime

_logger = logging.getLogger(__name__)


class ManualAttendanceRequest(models.Model):
    _name = "manual.attendance.request"
    _description = "Manual Attendance Request"
    # NOTE: no custom notification service — in-app/email notifications go
    # through Odoo's native ``mail.thread.message_notify``.
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "create_date DESC"
    _rec_name = "display_name"
    _check_company_auto = True

    # ══════════════════════════════════════════════════════════════════════
    # Data fields
    # ══════════════════════════════════════════════════════════════════════

    employee_id = fields.Many2one(
        "hr.employee",
        string="Employee",
        required=True,
        default=lambda self: self._default_employee_id(),
        tracking=True,
        help="The employee for whom the manual attendance is requested.",
    )

    user_id = fields.Many2one(
        "res.users",
        string="Requested By",
        related="employee_id.user_id",
        store=True,
        readonly=True,
    )

    date = fields.Date(
        string="Attendance Date",
        required=True,
        default=lambda self: fields.Date.context_today(self),
        tracking=True,
        help="The calendar date of the attendance.",
    )

    check_in = fields.Datetime(
        string="Check-In Time",
        required=True,
        tracking=True,
        help="The time the employee started work.",
    )

    check_out = fields.Datetime(
        string="Check-Out Time",
        required=True,
        tracking=True,
        help="The time the employee finished work.",
    )

    reason = fields.Text(
        string="Reason",
        required=True,
        tracking=True,
        help="Explain why manual attendance is needed "
             "(e.g., remote work, biometric device down, off-site meeting).",
    )

    attachment_ids = fields.Many2many(
        "ir.attachment",
        "manual_attendance_request_attachment_rel",
        "request_id",
        "attachment_id",
        string="Supporting Documents",
        help="Attach any supporting evidence (e.g., email, screenshot, approval).",
    )

    # ══════════════════════════════════════════════════════════════════════
    # State machine
    # ══════════════════════════════════════════════════════════════════════

    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("submitted", "Submitted"),
            ("approved", "Approved"),
            ("rejected", "Rejected"),
        ],
        string="Status",
        default="draft",
        required=True,
        index=True,
        tracking=True,
        group_expand="_read_group_state",
    )

    # ══════════════════════════════════════════════════════════════════════
    # Review fields
    # ══════════════════════════════════════════════════════════════════════

    reviewer_id = fields.Many2one(
        "res.users",
        string="Reviewed By",
        readonly=True,
        tracking=True,
        help="The HR Officer or Administrator who reviewed this request.",
    )

    review_remarks = fields.Text(
        string="Review Remarks",
        tracking=True,
        help="Optional remarks provided by the reviewer. "
             "HR/Admin should fill this before approving or rejecting.",
    )

    reviewed_date = fields.Datetime(
        string="Reviewed Date",
        readonly=True,
        tracking=True,
    )

    # ══════════════════════════════════════════════════════════════════════
    # Result
    # ══════════════════════════════════════════════════════════════════════

    attendance_id = fields.Many2one(
        "hr.attendance",
        string="Attendance Record",
        readonly=True,
        help="The hr.attendance record created/updated on approval.",
    )

    # ── Access flags for the views (compute-only, never stored) ─────────
    # ``readonly="not can_manage_all_requests"`` on ``employee_id`` keeps
    # the self-service form locked to the submitter's own employee, while
    # officers/administrators keep the free employee picker.

    can_manage_all_requests = fields.Boolean(
        string="Can Manage All Requests",
        compute="_compute_access_flags",
        help="True for HR Officers / Attendance Administrators / Settings "
             "administrators — they may file a request for any employee.",
    )

    own_employee_id = fields.Many2one(
        "hr.employee",
        string="Own Employee",
        compute="_compute_access_flags",
        help="The employee record linked to the current user.",
    )

    # ══════════════════════════════════════════════════════════════════════
    # Computed & metadata
    # ══════════════════════════════════════════════════════════════════════

    display_name = fields.Char(
        string="Summary",
        compute="_compute_display_name",
        store=True,
    )

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        related="employee_id.company_id",
        store=True,
        readonly=True,
        index=True,
    )

    # ══════════════════════════════════════════════════════════════════════
    # Defaults
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _default_employee_id(self):
        """Return the employee record linked to the current user, if any."""
        employee = self.env.user.employee_id
        if not employee:
            employee = self.env["hr.employee"].sudo().search(
                [("user_id", "=", self.env.user.id)], limit=1
            )
        return employee.id if employee else False

    # ══════════════════════════════════════════════════════════════════════
    # Access helpers (single source of truth for guards AND views)
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _user_can_manage(self):
        """True when the current user may manage requests for ANY employee
        (HR Officer, Attendance Administrator — implied officer — or a
        Settings administrator)."""
        return (
            self.env.user.has_group("hr_attendance.group_hr_attendance_officer")
            or self.env.user.has_group(
                "hr_attendance.group_hr_attendance_manager")
            or self.env.user.has_group("base.group_system")
        )

    @api.model
    def _user_own_employee(self):
        """The ``hr.employee`` linked to the current user (identity chain
        ``env.user`` → ``hr.employee.user_id``); empty recordset when the
        user has no linked employee.

        Archived employees are included — the link itself stays valid, and
        ``_check_employee_active`` separately rejects requests for inactive
        employees with a clear message."""
        employee = self.env.user.employee_id
        if not employee:
            employee = self.env["hr.employee"].sudo().with_context(
                active_test=False,
            ).search([("user_id", "=", self.env.user.id)], limit=1)
        return employee or self.env["hr.employee"]

    @api.depends_context("uid")
    def _compute_access_flags(self):
        can_manage = self._user_can_manage()
        own_employee = self._user_own_employee()
        for record in self:
            record.can_manage_all_requests = can_manage
            record.own_employee_id = own_employee

    # ══════════════════════════════════════════════════════════════════════
    # Computed methods
    # ══════════════════════════════════════════════════════════════════════

    @api.depends("employee_id", "date", "check_in", "check_out", "state")
    def _compute_display_name(self):
        for record in self:
            if record.employee_id and record.date:
                record.display_name = _(
                    "%(employee)s — %(date)s",
                    employee=record.sudo().employee_id.name,
                    date=record.date,
                )
            else:
                record.display_name = _("Manual Attendance Request")

    def _read_group_state(self, states, domain, order=None):
        """Show all states in kanban group even when empty."""
        return [s[0] for s in self._fields["state"].selection]

    # ══════════════════════════════════════════════════════════════════════
    # Constraints & validation
    # ══════════════════════════════════════════════════════════════════════

    @api.constrains("check_in", "check_out")
    def _check_times(self):
        """Check-out must be after check-in on the same date."""
        for record in self:
            if record.check_in and record.check_out:
                if record.check_out <= record.check_in:
                    raise ValidationError(_(
                        "Check-Out time (%(out)s) must be after "
                        "Check-In time (%(cin)s).",
                        out=record.check_out,
                        cin=record.check_in,
                    ))

    @api.constrains("employee_id", "date", "state")
    def _check_duplicate_request(self):
        """Prevent multiple submitted/approved requests for the same
        employee on the same date."""
        for record in self:
            if record.state in ("draft", "rejected"):
                continue
            # record.employee_id.id is the FK — no employee table read.
            domain = [
                ("employee_id", "=", record.employee_id.id),
                ("date", "=", record.date),
                ("state", "in", ("submitted", "approved")),
                ("id", "!=", record.id),
            ]
            if self.search_count(domain):
                raise ValidationError(_(
                    "A manual attendance request already exists for "
                    "%(employee)s on %(date)s. Please check existing "
                    "requests before submitting.",
                    employee=record.sudo().employee_id.name,
                    date=record.date,
                ))

    @api.constrains("employee_id", "date")
    def _check_overlapping_attendance(self):
        """Warn if an hr.attendance record already exists for this
        employee on this date (but don't block — HR can still override
        with a manual request)."""
        for record in self:
            if record.state != "submitted":
                continue
            Attendance = self.env["hr.attendance"]
            day_start = datetime.combine(record.date, datetime.min.time())
            day_end = day_start + timedelta(days=1)
            existing = Attendance.sudo().search([
                ("employee_id", "=", record.employee_id.id),
                ("check_in", ">=", day_start),
                ("check_in", "<", day_end),
            ], limit=1)
            if existing:
                # Log a note but don't block — HR can decide.
                record.message_post(
                    body=_(
                        "⚠️ An existing attendance record was found for "
                        "%(date)s (ID: #%(id)s, IN: %(cin)s). "
                        "Approving this request will update the existing record.",
                        date=record.date,
                        id=existing.id,
                        cin=format_datetime(self.env, existing.check_in, dt_format=False),
                    ),
                    subtype_xmlid="mail.mt_note",
                )

    @api.constrains("employee_id")
    def _check_employee_active(self):
        """Only active employees can submit manual attendance."""
        for record in self:
            emp = record.sudo().employee_id
            if emp and not emp.active:
                raise ValidationError(_(
                    "%s is not an active employee.",
                    emp.name,
                ))

    # ══════════════════════════════════════════════════════════════════════
    # Access guard & native notifications
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _ensure_allowed(self):
        """Server-side guard: the "No Attendance Access" tier may not use
        manual attendance at all.  Group is resolved by XML ID at runtime —
        no hardcoded database ids anywhere."""
        if self.env.user.has_group("usl_attendances.group_attendance_no_access"):
            raise AccessError(_(
                "Your user has No Attendance Access. Please contact your "
                "administrator if you need attendance access."
            ))

    def _notify_partners(self, subject, body, partner_ids):
        """Send an in-app / email notification through Odoo's native mail
        infrastructure (``mail.thread.message_notify``).  The acting user is
        never notified about their own action."""
        try:
            partners = self.env["res.partner"].browse(list(partner_ids)).exists()
            partners -= self.env.user.partner_id
            if not partners:
                return
            self.with_context(mail_notify_force_send=False).message_notify(
                partner_ids=partners.ids, subject=subject, body=body
            )
        except Exception as e:
            _logger.warning("Could not send partner notification: %s", e)


    @api.model
    def _group_partners(self, group_xmlids):
        """Resolve security groups by XML ID and return the partner ids of
        their active internal users."""
        data = self.env["ir.model.data"]
        groups = self.env["res.groups"].browse([
            data._xmlid_to_res_id(xid, raise_if_not_found=False)
            for xid in group_xmlids
        ]).exists()
        users = groups.mapped("user_ids").filtered(
            lambda u: u.active and not u.share
        )
        return users.mapped("partner_id").ids

    # ══════════════════════════════════════════════════════════════════════
    # State transitions
    # ══════════════════════════════════════════════════════════════════════

    def action_submit(self):
        """Submit the manual attendance request for HR review.

        Sends an in-app notification to HR Officers and Administrators
        via the native Odoo mail infrastructure.

        Uses sudo to access employee_id.name so non-HR profiles
        (Engineer, Finance, Delivery, etc.) whose employee record is
        gated behind ``hr.employee.public`` can still submit.
        """
        self._ensure_allowed()
        for record in self:
            if record.state != "draft":
                raise UserError(_(
                    "Only draft requests can be submitted."
                ))

            # Validate required fields — use sudo for employee access
            # to avoid hr.employee.public field restrictions for
            # non-HR profiles.
            emp = record.sudo().employee_id
            if not emp:
                raise UserError(_("Please select an employee."))
            if not record.date:
                raise UserError(_("Please select the attendance date."))
            if not record.check_in:
                raise UserError(_("Please specify the check-in time."))
            if not record.check_out:
                raise UserError(_("Please specify the check-out time."))
            if not record.reason:
                raise UserError(_("Please provide a reason for manual attendance."))
            if record.check_out <= record.check_in:
                raise UserError(_(
                    "Check-out time must be after check-in time."
                ))

            record.sudo().write({"state": "submitted"})

            emp_name = emp.name

            # ── Notify HR Officers and Administrators ──────────
            record._notify_partners(
                _("Manual Attendance Request — %(employee)s",
                  employee=emp_name),
                _(
                    "%(employee)s has submitted a manual attendance request "
                    "for %(date)s.<br/>"
                    "Check-In: %(cin)s<br/>"
                    "Check-Out: %(cout)s<br/>"
                    "Reason: %(reason)s<br/><br/>"
                    "Please review and approve or reject.",
                    employee=emp_name,
                    date=record.date,
                    cin=format_datetime(self.env, record.check_in, dt_format=False),
                    cout=format_datetime(self.env, record.check_out, dt_format=False),
                    reason=record.reason,
                ),
                record._group_partners([
                    "hr_attendance.group_hr_attendance_officer",
                    "base.group_system",
                ]),
            )

            _logger.info(
                "Manual attendance request #%s submitted by %s for %s on %s",
                record.id, emp_name, emp_name, record.date,
            )

    def action_approve(self):
        """Approve the request and create/update the hr.attendance record.

        The hr.attendance record is created via the day-based engine
        in usl_attendances, which handles:
            - One record per employee per calendar day
            - Real-time bus notifications to dashboards
            - Engine-computed status/worked_hours fields

        Any remarks entered in the review_remarks field before approval
        are preserved.

        Raises:
            UserError: if the record is not in 'submitted' state.
        """
        self._ensure_allowed()
        for record in self:
            if record.state != "submitted":
                raise UserError(_(
                    "Only submitted requests can be approved "
                    "(current: %(state)s).",
                    state=dict(self._fields["state"].selection).get(
                        record.state, record.state
                    ),
                ))

            # Only HR Officers / Attendance Administrators / Settings
            # administrators can approve
            if not self._user_can_manage():
                raise UserError(_(
                    "Only HR Officers or Administrators can approve "
                    "attendance requests."
                ))

            # ── Delegate attendance creation to the engine ────
            attendance = record._create_or_update_attendance()
            if not attendance:
                raise UserError(_(
                    "Failed to create the attendance record. "
                    "Please check the system logs."
                ))

            # ── Update the request ────────────────────────────
            remarks = record.review_remarks or ""
            record.sudo().write({
                "state": "approved",
                "reviewer_id": self.env.user.id,
                "review_remarks": remarks,
                "reviewed_date": fields.Datetime.now(),
                "attendance_id": attendance.id,
            })

            # ── Post approval message on chatter ──────────────
            record.message_post(
                body=_(
                    "✅ **Approved** by %(user)s.\n"
                    "Attendance record #%(att_id)s created/updated.",
                    user=self.env.user.name,
                    att_id=attendance.id,
                ),
                subtype_xmlid="mail.mt_note",
            )

            # ── Notify the employee ───────────────────────────
            record._notify_partners(
                _("Manual Attendance Approved — %(date)s",
                  date=record.date),
                _(
                    "Your manual attendance request for %(date)s has been "
                    "approved by %(reviewer)s.<br/>"
                    "Check-In: %(cin)s<br/>"
                    "Check-Out: %(cout)s<br/>"
                    "%(remarks)s<br/><br/>"
                    "The attendance has been recorded in the system.",
                    date=record.date,
                    reviewer=self.env.user.name,
                    cin=format_datetime(self.env, record.check_in, dt_format=False),
                    cout=format_datetime(self.env, record.check_out, dt_format=False),
                    remarks=_("Remarks: %s") % remarks if remarks else "",
                ),
                [record.user_id.partner_id.id] if record.user_id else [],
            )

            _logger.info(
                "Manual attendance request #%s APPROVED by %s → attendance #%s",
                record.id, self.env.user.name, attendance.id,
            )

    def action_reject(self):
        """Reject the request with optional remarks.

        Any remarks entered in the review_remarks field before rejection
        are preserved.

        Raises:
            UserError: if the record is not in 'submitted' state.
        """
        self._ensure_allowed()
        for record in self:
            if record.state != "submitted":
                raise UserError(_(
                    "Only submitted requests can be rejected "
                    "(current: %(state)s).",
                    state=dict(self._fields["state"].selection).get(
                        record.state, record.state
                    ),
                ))

            # Only HR Officers / Attendance Administrators / Settings
            # administrators can reject
            if not self._user_can_manage():
                raise UserError(_(
                    "Only HR Officers or Administrators can reject "
                    "attendance requests."
                ))

            remarks = record.review_remarks or ""
            record.sudo().write({
                "state": "rejected",
                "reviewer_id": self.env.user.id,
                "review_remarks": remarks,
                "reviewed_date": fields.Datetime.now(),
            })

            # ── Post rejection message on chatter ─────────────
            record.message_post(
                body=_(
                    "❌ **Rejected** by %(user)s.\n"
                    "Remarks: %(remarks)s",
                    user=self.env.user.name,
                    remarks=remarks or _("No remarks provided."),
                ),
                subtype_xmlid="mail.mt_note",
            )

            # ── Notify the employee ───────────────────────────
            record._notify_partners(
                _("Manual Attendance Rejected — %(date)s",
                  date=record.date),
                _(
                    "Your manual attendance request for %(date)s has been "
                    "rejected by %(reviewer)s.<br/><br/>"
                    "%(remarks)s<br/><br/>"
                    "You may submit a new request if needed.",
                    date=record.date,
                    reviewer=self.env.user.name,
                    remarks=_("Reason: %s") % remarks if remarks else "",
                ),
                [record.user_id.partner_id.id] if record.user_id else [],
            )

            _logger.info(
                "Manual attendance request #%s REJECTED by %s",
                record.id, self.env.user.name,
            )

    def action_reset_to_draft(self):
        """Reset a rejected request back to draft so the employee can edit
        and resubmit.

        HR Officers / Administrators may additionally reset an APPROVED
        request — the review bookkeeping is cleared so it can be properly
        re-submitted and re-approved.  Any attendance record created by the
        earlier approval is intentionally left untouched (it may hold
        original biometric punches that must not be lost); the reviewer is
        reminded in the chatter to check it if needed."""
        self._ensure_allowed()
        can_manage = self._user_can_manage()
        for record in self:
            if record.state not in ("rejected", "approved"):
                raise UserError(_(
                    "Only rejected or approved requests can be reset "
                    "to draft."
                ))
            if record.state == "approved" and not can_manage:
                raise UserError(_(
                    "Only HR Officers or Administrators can reset an "
                    "approved request."
                ))
            if not can_manage and record.user_id != self.env.user:
                raise UserError(_(
                    "Only the original submitter or an HR Officer can "
                    "reset this request."
                ))
            had_attendance = bool(record.attendance_id)
            record.sudo().write({
                "state": "draft",
                "reviewer_id": False,
                "review_remarks": False,
                "reviewed_date": False,
                "attendance_id": False,
            })
            record.message_post(
                body=_("Request reset to draft by %(user)s.",
                        user=self.env.user.name),
                subtype_xmlid="mail.mt_note",
            )
            if had_attendance:
                record.message_post(
                    body=_(
                        "ℹ️ This approved request had created/updated an "
                        "attendance record — that record is unchanged. "
                        "Review it under Attendances if needed."),
                    subtype_xmlid="mail.mt_note",
                )

    # ══════════════════════════════════════════════════════════════════════
    # Attendance record creation
    # ══════════════════════════════════════════════════════════════════════

    def _create_or_update_attendance(self):
        """Create or update an ``hr.attendance`` record for this request.

        Uses the day-based engine pattern from ``usl_attendances``:
        one record per employee per calendar date.  If a record already
        exists for this employee on this date, it is updated with the
        earliest check_in and latest check_out from this request.

        The actual ``hr.attendance.create()`` / ``write()`` inside
        ``usl_attendances`` triggers the bus service which pushes
        real-time dashboard updates to all connected browsers.

        Validation errors (overlap, joining date, …) propagate to the
        reviewer with their real message — they are NOT swallowed, so an
        approval can never silently skip the attendance update.

        Returns:
            hr.attendance recordset (single record).
        """
        self.ensure_one()
        Attendance = self.env["hr.attendance"].sudo()

        # ── Check for existing record for this employee × date ──
        day_start = datetime.combine(self.date, datetime.min.time())
        day_end = day_start + timedelta(days=1)

        existing = Attendance.search([
            ("employee_id", "=", self.employee_id.id),
            ("check_in", ">=", day_start),
            ("check_in", "<", day_end),
        ], limit=1)

        if existing:
            # ── Update existing record: set approved manual check_in and check_out ──
            existing.write({
                "check_in": self.check_in,
                "check_out": self.check_out,
            })
            return existing

        # ── Create a new attendance record ────────────────────────
        attendance = Attendance.create({
            "employee_id": self.employee_id.id,
            "check_in": self.check_in,
            "check_out": self.check_out,
        })
        _logger.info(
            "Manual attendance request #%s created hr.attendance #%s "
            "for employee %s",
            self.id, attendance.id, self.employee_id.sudo().name,
        )
        return attendance

    # ══════════════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Enforce the self-service rule at the ORM level.

        - Employees (self-service tier) can only file a request for the
          ``hr.employee`` linked to their own login — anything else is
          rejected, and the employee is always forced to their own record
          so the UI default cannot be tampered with via RPC.
        - HR Officers / Attendance Administrators / Settings admins keep
          the free employee picker (they file on behalf of employees).
        - The state always starts as Draft; injecting ``state`` directly
          (the old clickable-statusbar path) is rejected.
        """
        self._ensure_allowed()
        can_manage = self._user_can_manage()
        own_employee = self._user_own_employee()

        for vals in vals_list:
            # The workflow buttons are the only way to change the state.
            if not self.env.su and vals.get("state") not in (None, False, "draft"):
                raise AccessError(_(
                    "A manual attendance request always starts as Draft. "
                    "Use the Submit / Approve / Reject buttons to change "
                    "its status."
                ))

            if can_manage:
                # Officers / admins may file for any employee; keep the
                # original auto-resolve default when nothing was given.
                if "employee_id" not in vals and "user_id" not in vals:
                    if own_employee:
                        vals["employee_id"] = own_employee.id
                continue

            # ── Self-service tier: own employee ONLY ────────────────
            if not own_employee:
                raise AccessError(_(
                    "Your user is not linked to an employee record, so you "
                    "cannot create a manual attendance request. Please "
                    "contact HR."
                ))
            if vals.get("employee_id") and vals["employee_id"] != own_employee.id:
                raise AccessError(_(
                    "You can only create a manual attendance request for "
                    "yourself. Requests for another employee must be filed "
                    "by HR."
                ))
            vals["employee_id"] = own_employee.id

        records = super().create(vals_list)

        for record in records:
            record.message_post(
                body=_("Manual attendance request created for %(date)s.",
                        date=record.date),
                subtype_xmlid="mail.mt_note",
            )
            _logger.info(
                "Manual attendance request #%s created by %s",
                record.id, self.env.user.name,
            )

        return records

    def write(self, vals):
        """Enforce edit permissions at the ORM level.

        Rules:
            - The ``state`` may never be written RAW.  A state-only
              write — what dragging a card between the state columns of
              the kanban view does — is routed through the matching
              workflow method (``_route_state_change``), so approving by
              drag ALSO creates/updates the attendance record, records
              the reviewer and sends the notifications.  Combining the
              state with other fields in one write is rejected.
            - Employees may only edit their own DRAFT requests, can never
              switch ``employee_id`` to someone else, and can never edit
              a submitted/approved request.
            - HR Officers / Admins can edit any record at any time
              (except the state itself).

        The view-level protection (invisible buttons, read-only reviewer
        fields) complements this ORM guard for defence in depth.
        """
        # Deny tier may never write — checked before the sudo bypass so
        # the guard holds for every direct (non-sudo) call path.
        self._ensure_allowed()

        # sudo() writes from action methods skip this guard entirely
        if self.env.su:
            return super().write(vals)

        if "state" in vals:
            if set(vals) - {"state"}:
                raise UserError(_(
                    "The status cannot be changed together with other "
                    "fields. Use the Submit for Approval / Approve / "
                    "Reject / Reset to Draft buttons."
                ))
            return self._route_state_change(vals["state"])

        is_hr = self._user_can_manage()

        if not is_hr:
            own_employee = self._user_own_employee()
            for record in self:
                if record.state != "draft":
                    raise UserError(_(
                        "You cannot edit a request that has already been "
                        "submitted. Only HR Officers can modify submitted "
                        "requests."
                    ))
            if "employee_id" in vals:
                if not own_employee or vals["employee_id"] != own_employee.id:
                    raise AccessError(_(
                        "You cannot change the employee on your request — "
                        "a manual attendance request is always for "
                        "yourself."
                    ))

        return super().write(vals)

    def _route_state_change(self, new_state):
        """Run the workflow instead of a raw state write.

        Dragging a card between the state columns of the kanban view (or
        changing the status in an editable list) writes ONLY ``state``.
        That write is translated into the matching button action, so the
        full logic always runs: permission checks, attendance
        creation/update on approval, review bookkeeping and
        notifications.  An impossible transition raises the same clear
        error the button would, and the kanban drag is reverted.
        """
        actions = {
            "submitted": "action_submit",
            "approved": "action_approve",
            "rejected": "action_reject",
            "draft": "action_reset_to_draft",
        }
        if new_state not in actions:
            raise UserError(_("Unknown status: %s") % new_state)
        for record in self:
            if record.state == new_state:
                # Dropped back into the same column — nothing to do.
                continue
            getattr(record, actions[new_state])()
        return True

    # ══════════════════════════════════════════════════════════════════════
    # One-time repair for requests flipped to "approved" without review
    # ══════════════════════════════════════════════════════════════════════

    @api.model
    def _repair_unreviewed_approved(self):
        """Re-open requests stuck in ``approved`` without a review.

        Before the state write-guard existed, clicking the (then
        clickable) statusbar "Approved" chip flipped ``state`` through a
        plain write — no reviewer, no review date and no attendance
        record.  A genuine ``action_approve()`` ALWAYS stores
        ``attendance_id`` + ``reviewer_id`` + ``reviewed_date`` together
        with the state, so ``state = approved AND attendance_id IS NULL``
        is by construction invalid data.

        Those records are moved back to ``submitted`` so HR can approve
        them properly (which will then create/update the attendance).
        Guarded by an ``ir.config_parameter`` flag — runs once per
        database (install or upgrade), never twice.
        """
        param = "usl_attendances.manual_attendance_state_repaired"
        icp = self.env["ir.config_parameter"].sudo()
        if icp.get_param(param):
            return

        stuck = self.sudo().search([
            ("state", "=", "approved"),
            ("attendance_id", "=", False),
        ])
        for record in stuck:
            record.sudo().write({
                "state": "submitted",
                "reviewer_id": False,
                "reviewed_date": False,
            })
            record.message_post(
                body=_(
                    "This request was previously marked as Approved "
                    "without a review (the status was changed directly "
                    "instead of using the Approve button, so no "
                    "attendance was recorded). It has been re-opened for "
                    "proper approval."
                ),
                subtype_xmlid="mail.mt_note",
            )
        if stuck:
            _logger.info(
                "Re-opened %d unreviewed approved manual attendance "
                "request(s) for proper approval.", len(stuck),
            )
        icp.set_param(param, "1")
