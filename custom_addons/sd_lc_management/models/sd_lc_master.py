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

    # ── Terms & Conditions ─────────────────────────────────────────
    usance_days = fields.Integer(
        string='Usance Days',
        help='Number of days after B/L date for payment (for usance LCs)',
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

    @api.depends('lc_amount', 'payment_total')
    def _compute_lc_amount_available(self):
        """Calculate remaining available LC amount after payments."""
        for rec in self:
            rec.lc_amount_available = rec.lc_amount - rec.payment_total

    @api.depends('lc_amount', 'margin_percentage')
    def _compute_margin_amount(self):
        """Calculate the margin amount based on LC amount and percentage."""
        for rec in self:
            rec.margin_amount = rec.lc_amount * (rec.margin_percentage / 100.0)

    @api.depends('issue_date', 'usance_days', 'lc_type')
    def _compute_maturity_date(self):
        """Calculate maturity date from issue date plus usance days."""
        for rec in self:
            if rec.issue_date and rec.usance_days and rec.lc_type in (
                'usance', 'deferred'
            ):
                rec.maturity_date = rec.issue_date + timedelta(
                    days=rec.usance_days
                )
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
        self.write({'state': 'accepted'})

    def action_settle(self):
        """Mark LC as settled (payment completed)."""
        self._check_can_transition('settled')
        self.write({'state': 'settled'})

    def action_close(self):
        """Close the LC."""
        self._check_can_transition('closed')
        self.write({'state': 'closed'})

    def action_cancel(self):
        """Cancel the LC."""
        if self.state in ('settled', 'closed'):
            raise UserError(
                _('Cannot cancel a settled or closed LC.')
            )
        self.write({'state': 'cancelled'})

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

    def _get_approval_level(self):
        """Determine required approval level based on LC amount."""
        self.ensure_one()
        if self.lc_amount < 10000:
            return 'pm'
        elif self.lc_amount < 50000:
            return 'fd'
        return 'md'