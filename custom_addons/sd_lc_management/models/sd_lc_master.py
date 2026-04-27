# -*- coding: utf-8 -*-
from datetime import date, timedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class LcMaster(models.Model):
    """Letter of Credit master record with full lifecycle management."""

    _name = 'sd.lc.master'
    _description = 'Letter of Credit'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    # ── Identification ──────────────────────────────────────────────
    name = fields.Char(
        string='LC Number',
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _('New'),
    )
    reference = fields.Char(
        string='LC Reference',
        copy=False,
        help='External reference number for this LC',
    )

    # ── LC Type & Category ─────────────────────────────────────────
    lc_type = fields.Selection(
        [
            ('sight', 'Sight LC'),
            ('usance', 'Usance LC'),
            ('at_sight', 'At-Sight LC'),
            ('deferred', 'Deferred Payment LC'),
            ('revolving', 'Revolving LC'),
            ('back_to_back', 'Back-to-Back LC'),
        ],
        string='LC Type',
        required=True,
        tracking=True,
        default='sight',
    )
    lc_category = fields.Selection(
        [
            ('import', 'Import'),
            ('export', 'Export'),
        ],
        string='Category',
        default='import',
        required=True,
    )

    # ── Parties ────────────────────────────────────────────────────
    applicant_id = fields.Many2one(
        'res.partner',
        string='Applicant',
        required=True,
        tracking=True,
        domain=[('is_company', '=', True)],
        help='The party requesting the LC (typically your company)',
    )
    beneficiary_id = fields.Many2one(
        'res.partner',
        string='Beneficiary',
        required=True,
        tracking=True,
        domain=[('is_company', '=', True)],
        help='The party in whose favor the LC is issued (the supplier)',
    )
    issuing_bank_id = fields.Many2one(
        'res.partner',
        string='Issuing Bank',
        required=True,
        tracking=True,
        domain=[('is_company', '=', True)],
        help='The bank that issues the LC',
    )
    advising_bank_id = fields.Many2one(
        'res.partner',
        string='Advising Bank',
        tracking=True,
        domain=[('is_company', '=', True)],
        help='The bank that advises the LC to the beneficiary',
    )
    confirming_bank_id = fields.Many2one(
        'res.partner',
        string='Confirming Bank',
        domain=[('is_company', '=', True)],
        help='The bank that adds its confirmation to the LC',
    )
    reimbursing_bank_id = fields.Many2one(
        'res.partner',
        string='Reimbursing Bank',
        domain=[('is_company', '=', True)],
        help='The bank designated to reimburse the issuing bank',
    )

    # ── Financial Details ──────────────────────────────────────────
    currency_id = fields.Many2one(
        'res.currency',
        string='Currency',
        required=True,
        default=lambda self: self.env.company.currency_id,
    )
    lc_amount = fields.Monetary(
        string='LC Amount',
        currency_field='currency_id',
        required=True,
        tracking=True,
    )
    tolerance_plus = fields.Float(
        string='Tolerance (+) %',
        default=0.0,
        help='Positive tolerance percentage allowed on the LC amount',
    )
    tolerance_minus = fields.Float(
        string='Tolerance (-) %',
        default=0.0,
        help='Negative tolerance percentage allowed on the LC amount',
    )
    lc_amount_available = fields.Monetary(
        string='Available Amount',
        currency_field='currency_id',
        compute='_compute_lc_amount_available',
        store=True,
        help='LC amount minus payments already made',
    )
    margin_percentage = fields.Float(
        string='Margin %',
        default=10.0,
    )
    margin_amount = fields.Monetary(
        string='Margin Amount',
        currency_field='currency_id',
        compute='_compute_margin_amount',
        store=True,
    )
    exchange_rate = fields.Float(
        string='Exchange Rate',
        digits=(12, 6),
        default=1.0,
        help='Exchange rate at the time of LC opening',
    )

    # ── Dates ──────────────────────────────────────────────────────
    application_date = fields.Date(
        string='Application Date',
        default=fields.Date.context_today,
        tracking=True,
    )
    issue_date = fields.Date(
        string='Issue Date',
        tracking=True,
    )
    expiry_date = fields.Date(
        string='Expiry Date',
        required=True,
        tracking=True,
    )
    latest_shipment_date = fields.Date(
        string='Latest Shipment Date',
        tracking=True,
        help='Last date by which shipment must be made',
    )
    maturity_date = fields.Date(
        string='Maturity Date',
        compute='_compute_maturity_date',
        store=True,
        readonly=False,
    )

    # ── Usance / Deferred ──────────────────────────────────────────
    usance_days = fields.Integer(
        string='Usance Days',
        help='Number of days after B/L date for payment (for usance LCs)',
    )
    acceptance_date = fields.Date(
        string='Acceptance Date',
        tracking=True,
        help='Date when the issuing bank accepted the documents',
    )
    grace_days = fields.Integer(
        string='Grace Days',
        default=0,
        help='Additional days added to maturity date as grace period',
    )

    # ── Revolving LC ──────────────────────────────────────────────
    is_revolving = fields.Boolean(
        string='Is Revolving',
        compute='_compute_is_revolving',
        store=True,
    )
    revolving_type = fields.Selection(
        [
            ('cumulative', 'Cumulative'),
            ('non_cumulative', 'Non-Cumulative'),
        ],
        string='Revolving Type',
        help='Cumulative: unused amounts carry forward. '
        'Non-cumulative: unused amounts are forfeited each period.',
    )
    revolving_period = fields.Selection(
        [
            ('per_shipment', 'Per Shipment'),
            ('monthly', 'Monthly'),
            ('quarterly', 'Quarterly'),
            ('semi_annual', 'Semi-Annual'),
            ('annual', 'Annual'),
        ],
        string='Revolving Period',
        default='per_shipment',
    )
    max_revolving_count = fields.Integer(
        string='Max Revolving Count',
        default=1,
        help='Maximum number of times the LC can revolve',
    )
    current_revolving_number = fields.Integer(
        string='Current Revolving #',
        default=0,
        compute='_compute_revolving_number',
        store=True,
    )
    revolving_amount_per_period = fields.Monetary(
        string='Amount Per Period',
        currency_field='currency_id',
        help='Amount available per revolving period. '
        'If zero, full LC amount is available each period.',
    )
    total_drawdown_amount = fields.Monetary(
        string='Total Drawdown Amount',
        currency_field='currency_id',
        compute='_compute_drawdown_amounts',
        store=True,
        help='Total amount drawn across all revolving periods',
    )
    max_total_exposure = fields.Monetary(
        string='Max Total Exposure',
        currency_field='currency_id',
        compute='_compute_max_total_exposure',
        store=True,
        help='Maximum total amount across all revolutions',
    )
    last_reinstatement_date = fields.Date(
        string='Last Reinstatement Date',
    )

    # ── Back-to-Back LC ───────────────────────────────────────────
    is_back_to_back = fields.Boolean(
        string='Is Back-to-Back',
        compute='_compute_is_back_to_back',
        store=True,
    )
    parent_lc_id = fields.Many2one(
        'sd.lc.master',
        string='Parent LC',
        tracking=True,
        help='The original LC against which this back-to-back LC is issued',
    )
    child_lc_ids = fields.One2many(
        'sd.lc.master',
        'parent_lc_id',
        string='Child LCs',
    )
    child_lc_count = fields.Integer(
        string='Child LC Count',
        compute='_compute_child_lc_count',
    )
    parent_lc_state = fields.Selection(
        related='parent_lc_id.state',
        string='Parent LC Status',
    )
    total_child_lc_amount = fields.Monetary(
        string='Total Child LC Amount',
        currency_field='currency_id',
        compute='_compute_total_child_amount',
        store=True,
    )
    partial_shipment = fields.Selection(
        [
            ('allowed', 'Allowed'),
            ('not_allowed', 'Not Allowed'),
        ],
        string='Partial Shipment',
        default='allowed',
    )
    transshipment = fields.Selection(
        [
            ('allowed', 'Allowed'),
            ('not_allowed', 'Not Allowed'),
        ],
        string='Transshipment',
        default='allowed',
    )
    incoterm_id = fields.Many2one(
        'account.incoterms',
        string='Incoterm',
    )
    shipment_port_id = fields.Many2one(
        'sd.lc.port',
        string='Port of Loading',
        domain=[('is_loading', '=', True)],
    )
    destination_port_id = fields.Many2one(
        'sd.lc.port',
        string='Port of Discharge',
        domain=[('is_discharge', '=', True)],
    )
    goods_description = fields.Text(
        string='Goods Description',
    )
    special_instructions = fields.Text(
        string='Special Instructions',
    )
    bank_terms = fields.Text(
        string='Bank Terms & Conditions',
    )
    documents_required = fields.Text(
        string='Documents Required',
        help='List of documents required under this LC',
    )

    # ── Purchase Integration ───────────────────────────────────────
    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Purchase Order',
        tracking=True,
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )

    # ── State Management ───────────────────────────────────────────
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('submitted', 'Submitted'),
            ('pm_approved', 'PM Approved'),
            ('fd_approved', 'FD Approved'),
            ('md_approved', 'MD Approved'),
            ('bank_submitted', 'Bank Submitted'),
            ('opened', 'LC Opened'),
            ('shipped', 'Shipped'),
            ('docs_received', 'Docs Received'),
            ('accepted', 'Accepted'),
            ('settled', 'Settled'),
            ('closed', 'Closed'),
            ('cancelled', 'Cancelled'),
        ],
        string='Status',
        default='draft',
        required=True,
        tracking=True,
        copy=False,
    )
    state_group = fields.Selection(
        [
            ('draft', 'Draft'),
            ('approval', 'In Approval'),
            ('active', 'Active'),
            ('completed', 'Completed'),
            ('cancelled', 'Cancelled'),
        ],
        string='State Group',
        compute='_compute_state_group',
        store=True,
    )

    # ── One2many Relations ─────────────────────────────────────────
    amendment_ids = fields.One2many(
        'sd.lc.amendment', 'lc_master_id', string='Amendments',
    )
    shipment_ids = fields.One2many(
        'sd.lc.shipment', 'lc_master_id', string='Shipments',
    )
    document_ids = fields.One2many(
        'sd.lc.document', 'lc_master_id', string='Documents',
    )
    bank_charge_ids = fields.One2many(
        'sd.lc.bank.charge', 'lc_master_id', string='Bank Charges',
    )
    payment_ids = fields.One2many(
        'sd.lc.payment', 'lc_master_id', string='Payments',
    )
    alert_ids = fields.One2many(
        'sd.lc.alert', 'lc_master_id', string='Alerts',
    )

    # ── Computed Summary Fields ────────────────────────────────────
    amendment_count = fields.Integer(
        compute='_compute_amendment_count',
    )
    shipment_count = fields.Integer(
        compute='_compute_shipment_count',
    )
    document_count = fields.Integer(
        compute='_compute_document_count',
    )
    bank_charge_total = fields.Monetary(
        string='Total Bank Charges',
        currency_field='currency_id',
        compute='_compute_bank_charge_total',
    )
    payment_total = fields.Monetary(
        string='Total Payments',
        currency_field='currency_id',
        compute='_compute_payment_total',
    )
    days_to_expiry = fields.Integer(
        string='Days to Expiry',
        compute='_compute_days_to_expiry',
    )
    is_expiry_warning = fields.Boolean(
        string='Expiry Warning',
        compute='_compute_days_to_expiry',
    )

    # ── Notes ──────────────────────────────────────────────────────
    notes = fields.Html(
        string='Internal Notes',
    )

    # ══════════════════════════════════════════════════════════════
    # Compute Methods
    # ══════════════════════════════════════════════════════════════

    @api.depends('lc_amount', 'payment_total', 'lc_type', 'revolving_type',
                 'max_revolving_count', 'revolving_amount_per_period',
                 'total_drawdown_amount')
    def _compute_lc_amount_available(self):
        """Calculate remaining available LC amount after payments."""
        for rec in self:
            if rec.is_revolving:
                rec.lc_amount_available = rec._get_revolving_available()
            else:
                rec.lc_amount_available = rec.lc_amount - rec.payment_total

    @api.depends('lc_amount', 'margin_percentage')
    def _compute_margin_amount(self):
        """Calculate the margin amount based on LC amount and percentage."""
        for rec in self:
            rec.margin_amount = rec.lc_amount * (rec.margin_percentage / 100.0)

    @api.depends('issue_date', 'usance_days', 'lc_type',
                 'shipment_ids.bl_date', 'acceptance_date', 'grace_days')
    def _compute_maturity_date(self):
        """Calculate maturity date based on LC type.

        Usance: bl_date (from earliest shipment) + usance_days.
        Deferred: acceptance_date + usance_days.
        """
        for rec in self:
            if rec.lc_type == 'usance' and rec.usance_days:
                bl_date = rec._get_earliest_bl_date()
                base_date = bl_date or rec.issue_date
                if base_date:
                    rec.maturity_date = base_date + timedelta(
                        days=rec.usance_days + rec.grace_days
                    )
                else:
                    rec.maturity_date = False
            elif rec.lc_type == 'deferred' and rec.usance_days:
                if rec.acceptance_date:
                    rec.maturity_date = rec.acceptance_date + timedelta(
                        days=rec.usance_days + rec.grace_days
                    )
                else:
                    rec.maturity_date = False
            else:
                rec.maturity_date = False

    @api.depends('state')
    def _compute_state_group(self):
        """Map detailed state to simplified state group for filtering."""
        group_map = {
            'draft': 'draft',
            'submitted': 'approval',
            'pm_approved': 'approval',
            'fd_approved': 'approval',
            'md_approved': 'approval',
            'bank_submitted': 'approval',
            'opened': 'active',
            'shipped': 'active',
            'docs_received': 'active',
            'accepted': 'active',
            'settled': 'completed',
            'closed': 'completed',
            'cancelled': 'cancelled',
        }
        for rec in self:
            rec.state_group = group_map.get(rec.state, 'draft')

    @api.depends('amendment_ids')
    def _compute_amendment_count(self):
        """Count amendments linked to this LC."""
        for rec in self:
            rec.amendment_count = len(rec.amendment_ids)

    @api.depends('shipment_ids')
    def _compute_shipment_count(self):
        """Count shipments linked to this LC."""
        for rec in self:
            rec.shipment_count = len(rec.shipment_ids)

    @api.depends('document_ids')
    def _compute_document_count(self):
        """Count documents linked to this LC."""
        for rec in self:
            rec.document_count = len(rec.document_ids)

    @api.depends('bank_charge_ids')
    def _compute_bank_charge_total(self):
        """Sum all bank charges for this LC."""
        for rec in self:
            rec.bank_charge_total = sum(
                rec.bank_charge_ids.mapped('amount')
            )

    @api.depends('payment_ids')
    def _compute_payment_total(self):
        """Sum all payments made against this LC."""
        for rec in self:
            rec.payment_total = sum(
                rec.payment_ids.filtered(lambda p: p.state == 'done'
                                         ).mapped('amount')
            )

    @api.depends('expiry_date')
    def _compute_days_to_expiry(self):
        """Calculate days until LC expiry and set warning flag."""
        today = date.today()
        for rec in self:
            if rec.expiry_date:
                delta = (rec.expiry_date - today).days
                rec.days_to_expiry = delta
                rec.is_expiry_warning = delta <= 15 and delta >= 0
            else:
                rec.days_to_expiry = 0
                rec.is_expiry_warning = False

    @api.depends('lc_type')
    def _compute_is_revolving(self):
        for rec in self:
            rec.is_revolving = rec.lc_type == 'revolving'

    @api.depends('lc_type')
    def _compute_is_back_to_back(self):
        for rec in self:
            rec.is_back_to_back = rec.lc_type == 'back_to_back'

    @api.depends('shipment_ids', 'is_revolving', 'revolving_period',
                 'issue_date', 'max_revolving_count')
    def _compute_revolving_number(self):
        for rec in self:
            if rec.is_revolving:
                if rec.revolving_period == 'per_shipment':
                    rec.current_revolving_number = len(rec.shipment_ids)
                else:
                    rec.current_revolving_number = rec._calc_period_count()
            else:
                rec.current_revolving_number = 0

    @api.depends('payment_ids', 'payment_ids.state', 'lc_type')
    def _compute_drawdown_amounts(self):
        for rec in self:
            if rec.is_revolving:
                rec.total_drawdown_amount = sum(
                    rec.payment_ids.filtered(
                        lambda p: p.state == 'done'
                        and p.payment_type == 'settlement'
                    ).mapped('amount')
                )
            else:
                rec.total_drawdown_amount = 0.0

    @api.depends('lc_amount', 'max_revolving_count',
                 'revolving_amount_per_period', 'is_revolving')
    def _compute_max_total_exposure(self):
        for rec in self:
            if rec.is_revolving:
                per_period = rec.revolving_amount_per_period or rec.lc_amount
                rec.max_total_exposure = per_period * rec.max_revolving_count
            else:
                rec.max_total_exposure = 0.0

    @api.depends('parent_lc_id')
    def _compute_child_lc_count(self):
        for rec in self:
            rec.child_lc_count = len(rec.child_lc_ids)

    @api.depends('child_lc_ids', 'child_lc_ids.lc_amount',
                 'child_lc_ids.state')
    def _compute_total_child_amount(self):
        for rec in self:
            rec.total_child_lc_amount = sum(
                rec.child_lc_ids.filtered(
                    lambda c: c.state != 'cancelled'
                ).mapped('lc_amount')
            )

    # ══════════════════════════════════════════════════════════════
    # CRUD
    # ══════════════════════════════════════════════════════════════

    @api.model_create_multi
    def create(self, vals_list):
        """Create LC records with auto-sequenced names."""
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.lc.master'
                ) or _('New')
        return super().create(vals_list)

    @api.constrains('expiry_date', 'issue_date')
    def _check_dates(self):
        """Validate that expiry date is after issue date."""
        for rec in self:
            if rec.issue_date and rec.expiry_date and rec.expiry_date < rec.issue_date:
                raise ValidationError(
                    _('Expiry date must be after issue date.')
                )

    @api.constrains('lc_amount')
    def _check_lc_amount(self):
        """Validate that LC amount is positive."""
        for rec in self:
            if rec.lc_amount <= 0:
                raise ValidationError(
                    _('LC Amount must be greater than zero.')
                )

    @api.constrains('tolerance_plus', 'tolerance_minus')
    def _check_tolerance(self):
        """Validate tolerance percentages are between 0 and 100."""
        for rec in self:
            if not (0 <= rec.tolerance_plus <= 100):
                raise ValidationError(
                    _('Positive tolerance must be between 0 and 100.')
                )
            if not (0 <= rec.tolerance_minus <= 100):
                raise ValidationError(
                    _('Negative tolerance must be between 0 and 100.')
                )

    @api.constrains('max_revolving_count', 'revolving_amount_per_period',
                    'lc_type')
    def _check_revolving_fields(self):
        """Validate revolving LC fields."""
        for rec in self:
            if rec.is_revolving:
                if rec.max_revolving_count < 1:
                    raise ValidationError(
                        _('Max revolving count must be at least 1.')
                    )
                if rec.revolving_amount_per_period < 0:
                    raise ValidationError(
                        _('Amount per period cannot be negative.')
                    )

    @api.constrains('parent_lc_id', 'lc_amount', 'lc_type', 'currency_id',
                    'expiry_date')
    def _check_back_to_back_constraints(self):
        """Validate back-to-back LC constraints."""
        for rec in self:
            if rec.is_back_to_back and rec.parent_lc_id:
                parent = rec.parent_lc_id
                if rec.lc_amount > parent.lc_amount:
                    raise ValidationError(
                        _(
                            'Back-to-Back LC amount cannot exceed '
                            'parent LC amount (%(parent)s).',
                            parent=parent.lc_amount,
                        )
                    )
                if rec.currency_id != parent.currency_id:
                    raise ValidationError(
                        _(
                            'Back-to-Back LC currency must match '
                            'parent LC currency.'
                        )
                    )
                if (rec.expiry_date and parent.expiry_date
                        and rec.expiry_date > parent.expiry_date):
                    raise ValidationError(
                        _(
                            'Back-to-Back LC expiry must be before '
                            'parent LC expiry (%(parent)s).',
                            parent=parent.expiry_date,
                        )
                    )
                if parent.is_back_to_back:
                    raise ValidationError(
                        _(
                            'Cannot create a Back-to-Back LC against '
                            'another Back-to-Back LC.'
                        )
                    )
                total_children = sum(
                    parent.child_lc_ids.filtered(
                        lambda c: c.id != rec.id
                        and c.state != 'cancelled'
                    ).mapped('lc_amount')
                )
                if total_children + rec.lc_amount > parent.lc_amount:
                    raise ValidationError(
                        _(
                            'Total child LC amounts (%(total)s) would exceed '
                            'parent LC amount (%(parent)s).',
                            total=total_children + rec.lc_amount,
                            parent=parent.lc_amount,
                        )
                    )

    # ══════════════════════════════════════════════════════════════
    # Workflow Actions
    # ══════════════════════════════════════════════════════════════

    def action_submit(self):
        """Submit LC for approval."""
        self._check_can_transition('submitted')
        self._validate_mandatory_fields()
        self.write({'state': 'submitted'})

    def action_pm_approve(self):
        """PM approves the LC."""
        self._check_can_transition('pm_approved')
        self.write({'state': 'pm_approved'})

    def action_fd_approve(self):
        """FD approves the LC."""
        self._check_can_transition('fd_approved')
        if self.lc_amount >= 10000:
            if self.state != 'pm_approved':
                raise UserError(
                    _('PM must approve before FD for LCs >= $10,000.')
                )
        self.write({'state': 'fd_approved'})

    def action_md_approve(self):
        """MD approves the LC."""
        self._check_can_transition('md_approved')
        if self.lc_amount >= 50000:
            if self.state != 'fd_approved':
                raise UserError(
                    _('FD must approve before MD for LCs >= $50,000.')
                )
        self.write({'state': 'md_approved'})

    def action_bank_submit(self):
        """Submit LC to the bank."""
        self._check_can_transition('bank_submitted')
        self.write({'state': 'bank_submitted'})

    def action_open(self):
        """Mark LC as opened by the bank."""
        self._check_can_transition('opened')
        if not self.issue_date:
            self.write({
                'state': 'opened',
                'issue_date': fields.Date.context_today(self),
            })
        else:
            self.write({'state': 'opened'})

    def action_mark_shipped(self):
        """Mark LC as shipped."""
        self._check_can_transition('shipped')
        self.write({'state': 'shipped'})

    def action_docs_received(self):
        """Mark that documents have been received."""
        self._check_can_transition('docs_received')
        self.write({'state': 'docs_received'})

    def action_accept(self):
        """Mark LC documents as accepted."""
        self._check_can_transition('accepted')
        for rec in self:
            vals = {'state': 'accepted'}
            if not rec.acceptance_date:
                vals['acceptance_date'] = fields.Date.context_today(rec)
            if rec.lc_type == 'at_sight':
                rec._validate_all_docs_verified()
            if rec.lc_type == 'sight':
                rec._generate_sight_payment_alert()
            rec.write(vals)

    def action_settle(self):
        """Mark LC as settled (payment completed)."""
        self._check_can_transition('settled')
        self.write({'state': 'settled'})

    def action_close(self):
        """Close the LC."""
        self._check_can_transition('closed')
        for rec in self:
            rec.write({'state': 'closed'})
            if rec.child_lc_ids:
                rec.child_lc_ids._notify_parent_closed()

    def action_cancel(self):
        """Cancel the LC."""
        if self.state in ('settled', 'closed'):
            raise UserError(
                _('Cannot cancel a settled or closed LC.')
            )
        for rec in self:
            rec.write({'state': 'cancelled'})
            if rec.child_lc_ids:
                rec.child_lc_ids._notify_parent_cancelled()

    def action_reset_to_draft(self):
        """Reset cancelled LC back to draft."""
        if self.state != 'cancelled':
            raise UserError(
                _('Only cancelled LCs can be reset to draft.')
            )
        self.write({'state': 'draft'})

    # ══════════════════════════════════════════════════════════════
    # Smart Buttons
    # ══════════════════════════════════════════════════════════════

    def action_view_amendments(self):
        """Open amendment list for this LC."""
        return self._get_action_for_relation(
            'sd_lc_management.action_lc_amendment', 'amendment_ids'
        )

    def action_view_shipments(self):
        """Open shipment list for this LC."""
        return self._get_action_for_relation(
            'sd_lc_management.action_lc_shipment', 'shipment_ids'
        )

    def action_view_documents(self):
        """Open document list for this LC."""
        return self._get_action_for_relation(
            'sd_lc_management.action_lc_document', 'document_ids'
        )

    def action_view_payments(self):
        """Open payment list for this LC."""
        return self._get_action_for_relation(
            'sd_lc_management.action_lc_payment', 'payment_ids'
        )

    def _get_action_for_relation(self, action_xmlid, field_name):
        """Helper to build smart button action windows."""
        self.ensure_one()
        action = self.env['ir.actions.act_window']._for_xml_id(action_xmlid)
        action['domain'] = [('lc_master_id', '=', self.id)]
        action['context'] = {
            'default_lc_master_id': self.id,
        }
        return action

    # ══════════════════════════════════════════════════════════════
    # Internal Helpers
    # ══════════════════════════════════════════════════════════════

    def _check_can_transition(self, target_state):
        """Validate that the current state allows transition to target."""
        transition_map = {
            'submitted': ['draft'],
            'pm_approved': ['submitted'],
            'fd_approved': ['pm_approved'],
            'md_approved': ['fd_approved'],
            'bank_submitted': ['md_approved'],
            'opened': ['bank_submitted'],
            'shipped': ['opened'],
            'docs_received': ['shipped'],
            'accepted': ['docs_received'],
            'settled': ['accepted'],
            'closed': ['settled'],
        }
        allowed_from = transition_map.get(target_state, [])
        for rec in self:
            if rec.state not in allowed_from:
                raise UserError(
                    _(
                        'Cannot transition LC from %(state)s to %(target)s.',
                        state=rec.state,
                        target=target_state,
                    )
                )

    def _validate_mandatory_fields(self):
        """Ensure all required fields are filled before submission."""
        for rec in self:
            missing = []
            if not rec.beneficiary_id:
                missing.append(_('Beneficiary'))
            if not rec.issuing_bank_id:
                missing.append(_('Issuing Bank'))
            if not rec.expiry_date:
                missing.append(_('Expiry Date'))
            if not rec.lc_amount:
                missing.append(_('LC Amount'))
            if missing:
                raise ValidationError(
                    _(
                        'The following fields are required: %(fields)s',
                        fields=', '.join(missing),
                    )
                )
            # Type-specific validations
            if rec.lc_type in ('usance', 'deferred'):
                if not rec.usance_days or rec.usance_days <= 0:
                    raise ValidationError(
                        _('Usance days is required for Usance/Deferred LCs.')
                    )
            if rec.is_revolving:
                if not rec.revolving_type:
                    raise ValidationError(
                        _('Revolving type is required for Revolving LCs.')
                    )
                if rec.max_revolving_count < 1:
                    raise ValidationError(
                        _('Max revolving count must be at least 1.')
                    )
            if rec.is_back_to_back:
                if not rec.parent_lc_id:
                    raise ValidationError(
                        _('Parent LC is required for Back-to-Back LCs.')
                    )
                if rec.parent_lc_id.state in ('draft', 'cancelled'):
                    raise ValidationError(
                        _('Parent LC must be active (not draft or cancelled).')
                    )

    def _get_approval_level(self):
        """Determine required approval level based on LC amount."""
        self.ensure_one()
        if self.lc_amount < 10000:
            return 'pm'
        elif self.lc_amount < 50000:
            return 'fd'
        return 'md'

    # ══════════════════════════════════════════════════════════════
    # Usance / Deferred Helpers
    # ══════════════════════════════════════════════════════════════

    def _get_earliest_bl_date(self):
        """Return the earliest B/L date from linked shipments."""
        self.ensure_one()
        dates = self.shipment_ids.filtered('bl_date').mapped('bl_date')
        return min(dates) if dates else False

    # ══════════════════════════════════════════════════════════════
    # Sight / At-Sight Helpers
    # ══════════════════════════════════════════════════════════════

    def _generate_sight_payment_alert(self):
        """Generate immediate payment alert for Sight LC upon acceptance."""
        self.ensure_one()
        existing = self.env['sd.lc.alert'].search([
            ('lc_master_id', '=', self.id),
            ('alert_type', '=', 'payment_due'),
            ('is_resolved', '=', False),
        ], limit=1)
        if not existing:
            self.env['sd.lc.alert'].create({
                'name': 'Payment due for Sight LC %s' % self.name,
                'lc_master_id': self.id,
                'alert_type': 'payment_due',
                'severity': 'critical',
                'description': (
                    'Sight LC %s has been accepted. '
                    'Payment of %s %s is due immediately.'
                    % (self.name, self.lc_amount, self.currency_id.name)
                ),
                'due_date': fields.Date.context_today(self),
            })

    def _validate_all_docs_verified(self):
        """Ensure all required documents are verified (for at-sight LCs)."""
        self.ensure_one()
        required_docs = self.document_ids.filtered('is_required')
        if not required_docs:
            raise ValidationError(
                _('At-Sight LC requires at least one document in the checklist.')
            )
        unverified = required_docs.filtered(
            lambda d: d.state not in ('verified', 'waived')
        )
        if unverified:
            raise ValidationError(
                _(
                    'Cannot accept At-Sight LC: %(count)d required '
                    'document(s) are not yet verified.',
                    count=len(unverified),
                )
            )

    def action_generate_document_checklist(self):
        """Auto-generate required document checklist based on LC type."""
        self.ensure_one()
        if self.document_ids:
            raise UserError(
                _('Document checklist already exists. '
                  'Remove existing documents first.')
            )
        type_doc_map = {
            'sight': ['BL', 'CI', 'PL', 'CO', 'INS', 'BE'],
            'at_sight': ['BL', 'CI', 'PL', 'CO', 'INS', 'BE'],
            'usance': ['BL', 'CI', 'PL', 'CO', 'INS', 'BE'],
            'deferred': ['BL', 'CI', 'PL', 'CO', 'INS'],
            'revolving': ['BL', 'CI', 'PL', 'CO', 'INS', 'BE'],
            'back_to_back': ['BL', 'CI', 'PL', 'CO', 'INS', 'BE', 'SA'],
        }
        required_codes = type_doc_map.get(self.lc_type, [])
        DocType = self.env['sd.lc.document.type']
        for code in required_codes:
            doc_type = DocType.search([('code', '=', code)], limit=1)
            if doc_type:
                self.env['sd.lc.document'].create({
                    'lc_master_id': self.id,
                    'document_type_id': doc_type.id,
                    'is_required': doc_type.is_required,
                })

    # ══════════════════════════════════════════════════════════════
    # Revolving LC Helpers
    # ══════════════════════════════════════════════════════════════

    def _get_revolving_available(self):
        """Calculate available amount for revolving LC."""
        self.ensure_one()
        if self.current_revolving_number >= self.max_revolving_count:
            return 0.0
        per_period = self.revolving_amount_per_period or self.lc_amount
        if self.revolving_type == 'cumulative':
            return max(0.0, self.max_total_exposure - self.total_drawdown_amount)
        else:
            current_period_drawdown = self._get_current_period_drawdown()
            return max(0.0, per_period - current_period_drawdown)

    def _get_current_period_drawdown(self):
        """Get settlement payments for the current revolving period."""
        self.ensure_one()
        payments = self.payment_ids.filtered(
            lambda p: p.state == 'done'
            and p.payment_type == 'settlement'
        )
        return sum(payments.mapped('amount'))

    def _calc_period_count(self):
        """Calculate period count based on revolving_period setting."""
        self.ensure_one()
        if not self.issue_date:
            return 0
        today = date.today()
        delta_days = (today - self.issue_date).days
        if delta_days <= 0:
            return 0
        period_map = {
            'monthly': 30,
            'quarterly': 90,
            'semi_annual': 180,
            'annual': 365,
        }
        days_per_period = period_map.get(self.revolving_period, 30)
        return delta_days // days_per_period

    def action_reinstate_revolving(self):
        """Manually reinstate the revolving LC amount for the next period."""
        self.ensure_one()
        if not self.is_revolving:
            raise UserError(
                _('Reinstatement is only applicable for Revolving LCs.')
            )
        if self.current_revolving_number >= self.max_revolving_count:
            raise ValidationError(
                _(
                    'Maximum revolving count (%(max)d) has been reached.',
                    max=self.max_revolving_count,
                )
            )
        self.write({
            'last_reinstatement_date': fields.Date.context_today(self),
        })
        self.message_post(
            body='Revolving LC reinstated. Period #%d of %d.'
            % (self.current_revolving_number + 1, self.max_revolving_count)
        )

    # ══════════════════════════════════════════════════════════════
    # Back-to-Back LC Helpers
    # ══════════════════════════════════════════════════════════════

    def action_view_child_lcs(self):
        """Open child LCs (back-to-back) for this parent LC."""
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sd.lc.master',
            'view_mode': 'list,form',
            'domain': [('parent_lc_id', '=', self.id)],
            'name': _('Child LCs'),
        }

    def _notify_parent_cancelled(self):
        """Handle notification when parent LC is cancelled."""
        for rec in self:
            rec.message_post(
                body='Parent LC %s has been cancelled. '
                'Please review this Back-to-Back LC.'
                % rec.parent_lc_id.name
            )
            self.env['sd.lc.alert'].create({
                'name': 'Parent LC %s cancelled' % rec.parent_lc_id.name,
                'lc_master_id': rec.id,
                'alert_type': 'parent_lc_change',
                'severity': 'critical',
                'description': (
                    'Parent LC %s has been cancelled. '
                    'This Back-to-Back LC may need to be cancelled or amended.'
                    % rec.parent_lc_id.name
                ),
            })

    def _notify_parent_closed(self):
        """Handle notification when parent LC is closed/settled."""
        for rec in self:
            rec.message_post(
                body='Parent LC %s has been closed.'
                % rec.parent_lc_id.name
            )