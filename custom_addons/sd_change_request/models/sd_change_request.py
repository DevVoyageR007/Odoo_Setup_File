# -*- coding: utf-8 -*-
from odoo import api, fields, models, _
from odoo.exceptions import UserError


class ChangeRequest(models.Model):
    """Change Request for sale orders and invoices."""

    _name = 'sd.change.request'
    _description = 'Change Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    # ── Identification ────────────────────────────────────────────
    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New',
    )
    source_model = fields.Selection([
        ('sale_order', 'Sales Order'),
        ('invoice', 'Invoice'),
    ], string='Source', required=True)
    sale_order_id = fields.Many2one(
        'sale.order',
        string='Sales Order',
        tracking=True,
    )
    invoice_id = fields.Many2one(
        'account.move',
        string='Invoice',
        domain=[('move_type', '=', 'out_invoice')],
        tracking=True,
    )
    partner_id = fields.Many2one(
        'res.partner', string='Customer',
        compute='_compute_source_info', store=True,
    )
    company_id = fields.Many2one(
        'res.company', string='Company',
        compute='_compute_source_info', store=True,
    )
    currency_id = fields.Many2one(
        'res.currency', string='Currency',
        compute='_compute_source_info',
    )
    amount_total = fields.Monetary(
        string='Total',
        compute='_compute_source_info',
        currency_field='currency_id',
    )

    # ── Workflow ──────────────────────────────────────────────────
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('applied', 'Applied'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ], default='draft', tracking=True, copy=False)
    reason = fields.Text(
        string='Reason for Change',
        required=True,
    )
    attachment = fields.Binary(
        string='Supporting Document',
        attachment=True,
    )
    attachment_filename = fields.Char('Filename')

    # ── Request info ──────────────────────────────────────────────
    requested_by_id = fields.Many2one(
        'res.users', string='Requested By',
        default=lambda self: self.env.user, readonly=True, tracking=True,
    )
    approved_by_id = fields.Many2one(
        'res.users', string='Approved By', readonly=True, copy=False,
    )
    approved_date = fields.Datetime(
        string='Approved On', readonly=True, copy=False,
    )
    rejected_by_id = fields.Many2one(
        'res.users', string='Rejected By', readonly=True, copy=False,
    )
    rejected_date = fields.Datetime(
        string='Rejected On', readonly=True, copy=False,
    )
    rejection_reason = fields.Text(
        string='Rejection Reason', readonly=True, copy=False,
    )

    # ── Change request lines ──────────────────────────────────────
    change_request_line_ids = fields.One2many(
        'sd.change.request.line', 'change_request_id',
        string='Line Changes',
    )

    # ── Original header data (computed, readonly display) ─────────
    old_payment_term_id = fields.Many2one(
        'account.payment.term', string='Payment Terms',
        compute='_compute_old_header_data',
    )
    old_pricelist_id = fields.Many2one(
        'product.pricelist', string='Pricelist',
        compute='_compute_old_header_data',
    )
    old_validity_date = fields.Date(
        string='Validity Date',
        compute='_compute_old_header_data',
    )
    old_invoice_date_due = fields.Date(
        string='Due Date',
        compute='_compute_old_header_data',
    )
    old_date_order = fields.Datetime(
        string='Order Date',
        compute='_compute_old_header_data',
    )
    old_invoice_date = fields.Date(
        string='Invoice Date',
        compute='_compute_old_header_data',
    )
    old_amount_untaxed = fields.Monetary(
        string='Untaxed Amount',
        compute='_compute_old_header_data',
        currency_field='currency_id',
    )
    old_amount_tax = fields.Monetary(
        string='Tax',
        compute='_compute_old_header_data',
        currency_field='currency_id',
    )
    old_amount_total = fields.Monetary(
        string='Total',
        compute='_compute_old_header_data',
        currency_field='currency_id',
    )

    # ── New header values (editable) ──────────────────────────────
    new_payment_term_id = fields.Many2one(
        'account.payment.term', string='New Payment Terms',
    )
    new_pricelist_id = fields.Many2one(
        'product.pricelist', string='New Pricelist',
    )
    new_validity_date = fields.Date(
        string='New Validity Date',
    )
    new_invoice_date_due = fields.Date(
        string='New Due Date',
    )

    # ── Original lines for readonly display ───────────────────────
    original_so_line_ids = fields.Many2many(
        'sale.order.line',
        string='Original SO Lines',
        compute='_compute_original_lines',
    )
    original_invoice_line_ids = fields.Many2many(
        'account.move.line',
        string='Original Invoice Lines',
        compute='_compute_original_lines',
    )

    # ── Reversal references ───────────────────────────────────────
    credit_note_id = fields.Many2one(
        'account.move', string='Credit Note',
        domain=[('move_type', '=', 'out_refund')],
        readonly=True, copy=False,
    )
    new_invoice_id = fields.Many2one(
        'account.move', string='New Invoice',
        domain=[('move_type', '=', 'out_invoice')],
        readonly=True, copy=False,
    )

    # ── Blocking ──────────────────────────────────────────────────
    is_blocked = fields.Boolean(
        string='Blocked', compute='_compute_is_blocked',
    )
    block_reason = fields.Char(
        string='Block Reason', compute='_compute_is_blocked',
    )

    remarks = fields.Char(string='remarks')

    # ================================================================
    #  Computed
    # ================================================================

    @api.depends('source_model', 'sale_order_id', 'invoice_id')
    def _compute_source_info(self):
        for rec in self:
            rec.partner_id = False
            rec.company_id = False
            rec.currency_id = False
            rec.amount_total = 0.0
            if rec.source_model == 'sale_order' and rec.sale_order_id:
                so = rec.sale_order_id
                rec.partner_id = so.partner_id
                rec.company_id = so.company_id
                rec.currency_id = so.currency_id
                rec.amount_total = so.amount_total
            elif rec.source_model == 'invoice' and rec.invoice_id:
                inv = rec.invoice_id
                rec.partner_id = inv.partner_id
                rec.company_id = inv.company_id
                rec.currency_id = inv.currency_id
                rec.amount_total = inv.amount_total

    @api.depends('source_model', 'sale_order_id', 'invoice_id')
    def _compute_old_header_data(self):
        for rec in self:
            rec.old_payment_term_id = False
            rec.old_pricelist_id = False
            rec.old_validity_date = False
            rec.old_invoice_date_due = False
            rec.old_date_order = False
            rec.old_invoice_date = False
            rec.old_amount_untaxed = 0.0
            rec.old_amount_tax = 0.0
            rec.old_amount_total = 0.0
            if rec.source_model == 'sale_order' and rec.sale_order_id:
                so = rec.sale_order_id
                rec.old_payment_term_id = so.payment_term_id
                rec.old_pricelist_id = so.pricelist_id
                rec.old_validity_date = so.validity_date
                rec.old_date_order = so.date_order
                rec.old_amount_untaxed = so.amount_untaxed
                rec.old_amount_tax = so.amount_tax
                rec.old_amount_total = so.amount_total
            elif rec.source_model == 'invoice' and rec.invoice_id:
                inv = rec.invoice_id
                rec.old_payment_term_id = inv.payment_term_id
                rec.old_invoice_date_due = inv.invoice_date_due
                rec.old_invoice_date = inv.invoice_date
                rec.old_amount_untaxed = inv.amount_untaxed
                rec.old_amount_tax = inv.amount_tax
                rec.old_amount_total = inv.amount_total

    @api.depends('source_model', 'sale_order_id', 'invoice_id')
    def _compute_original_lines(self):
        for rec in self:
            rec.original_so_line_ids = [(5, 0, 0)]
            rec.original_invoice_line_ids = [(5, 0, 0)]
            if rec.source_model == 'sale_order' and rec.sale_order_id:
                lines = rec.sale_order_id.order_line.filtered(
                    lambda l: l.product_id
                )
                rec.original_so_line_ids = [(6, 0, lines.ids)]
            elif rec.source_model == 'invoice' and rec.invoice_id:
                lines = rec.invoice_id.invoice_line_ids.filtered(
                    lambda l: l.display_type == 'product'
                )
                rec.original_invoice_line_ids = [(6, 0, lines.ids)]

    @api.depends('source_model', 'sale_order_id', 'invoice_id')
    def _compute_is_blocked(self):
        for rec in self:
            blocked = False
            reason = ''
            if rec.source_model == 'sale_order' and rec.sale_order_id:
                so = rec.sale_order_id
                paid_inv = so.invoice_ids.filtered(
                    lambda i: i.move_type == 'out_invoice'
                    and i.payment_state in ('paid', 'in_payment')
                )
                if paid_inv:
                    blocked = True
                    reason = _('One or more invoices are paid or in payment.')
                elif so.picking_ids.filtered(lambda p: p.state == 'done'):
                    blocked = True
                    reason = _('One or more deliveries have been validated.')
            elif rec.source_model == 'invoice' and rec.invoice_id:
                inv = rec.invoice_id
                if inv.payment_state in ('paid', 'in_payment'):
                    blocked = True
                    reason = _('Invoice payment is posted.')
            rec.is_blocked = blocked
            rec.block_reason = reason

    # ================================================================
    #  Onchange – auto-populate lines when source is selected
    # ================================================================

    @api.onchange('sale_order_id')
    def _onchange_sale_order_id(self):
        self.ensure_one()
        if not self.sale_order_id:
            self.change_request_line_ids = [(5, 0, 0)]
            return
        so = self.sale_order_id
        lines = [(5, 0, 0)]
        for sol in so.order_line.filtered(lambda l: l.product_id):
            tax_ids = sol.tax_ids.ids
            lines.append((0, 0, {
                'source_line_model': 'sale_order_line',
                'sale_order_line_id': sol.id,
                'sequence': sol.sequence,
                'old_product_id': sol.product_id.id,
                'old_name': sol.name,
                'old_quantity': sol.product_uom_qty,
                'old_price_unit': sol.price_unit,
                'old_discount': sol.discount,
                'old_tax_ids': [(6, 0, tax_ids)],
                'new_product_id': sol.product_id.id,
                'new_name': sol.name,
                'new_quantity': sol.product_uom_qty,
                'new_price_unit': sol.price_unit,
                'new_discount': sol.discount,
                'new_tax_ids': [(6, 0, tax_ids)],
            }))
        self.change_request_line_ids = lines

    @api.onchange('invoice_id')
    def _onchange_invoice_id(self):
        self.ensure_one()
        if not self.invoice_id:
            self.change_request_line_ids = [(5, 0, 0)]
            return
        inv = self.invoice_id
        lines = [(5, 0, 0)]
        for aml in inv.invoice_line_ids.filtered(
            lambda l: l.display_type == 'product'
        ):
            tax_ids = aml.tax_ids.ids
            lines.append((0, 0, {
                'source_line_model': 'invoice_line',
                'invoice_line_id': aml.id,
                'sequence': aml.sequence,
                'old_product_id': aml.product_id.id,
                'old_name': aml.name,
                'old_quantity': aml.quantity,
                'old_price_unit': aml.price_unit,
                'old_discount': aml.discount,
                'old_tax_ids': [(6, 0, tax_ids)],
                'new_product_id': aml.product_id.id,
                'new_name': aml.name,
                'new_quantity': aml.quantity,
                'new_price_unit': aml.price_unit,
                'new_discount': aml.discount,
                'new_tax_ids': [(6, 0, tax_ids)],
            }))
        self.change_request_line_ids = lines

    # ================================================================
    #  CRUD
    # ================================================================

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.change.request',
                ) or 'New'
        return super().create(vals_list)

    # ================================================================
    #  Workflow Actions
    # ================================================================

    def action_submit(self):
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('Only draft requests can be submitted.'))
            if not rec.change_request_line_ids:
                raise UserError(_('At least one change line is required.'))
            has_line_changes = any(
                l.has_changes for l in rec.change_request_line_ids
            )
            has_header_changes = rec._has_header_changes()
            if not has_line_changes and not has_header_changes:
                raise UserError(
                    _('No changes detected. Modify at least one field.'),
                )
            if not rec.reason:
                raise UserError(_('A reason for change is required.'))
            if not rec.attachment:
                raise UserError(_('A supporting document is required.'))
            if rec.is_blocked:
                raise UserError(
                    _('Cannot submit: %s', rec.block_reason),
                )
        self.write({'state': 'pending'})
        self._send_approval_notification()

    def action_approve(self):
        for rec in self:
            if rec.state != 'pending':
                raise UserError(_('Only pending requests can be approved.'))
            if not self.env.user.has_group(
                'sd_change_request.group_sd_change_request_approver'
            ):
                raise UserError(_('Only approvers can approve change requests.'))
            if rec.is_blocked:
                raise UserError(
                    _('Cannot approve: %s', rec.block_reason),
                )
            rec.write({
                'state': 'approved',
                'approved_by_id': self.env.user.id,
                'approved_date': fields.Datetime.now(),
            })
            rec._apply_changes()

    def action_reject(self):
        self.ensure_one()
        return {
            'name': _('Reject Change Request'),
            'type': 'ir.actions.act_window',
            'res_model': 'sd.change.request.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_change_request_id': self.id,
            },
        }

    def action_cancel(self):
        self.write({'state': 'cancelled'})

    def action_reset_to_draft(self):
        self.write({'state': 'draft'})

    # ── Smart Button Actions ──────────────────────────────────────

    def action_view_source_document(self):
        self.ensure_one()
        if self.source_model == 'sale_order' and self.sale_order_id:
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'sale.order',
                'res_id': self.sale_order_id.id,
                'view_mode': 'form',
                'target': 'current',
            }
        elif self.source_model == 'invoice' and self.invoice_id:
            return {
                'type': 'ir.actions.act_window',
                'res_model': 'account.move',
                'res_id': self.invoice_id.id,
                'view_mode': 'form',
                'target': 'current',
            }

    def action_view_credit_note(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': self.credit_note_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

    def action_view_new_invoice(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'res_id': self.new_invoice_id.id,
            'view_mode': 'form',
            'target': 'current',
        }

    # ── Notifications ─────────────────────────────────────────────

    def _send_approval_notification(self):
        approvers = self.env.ref(
            'sd_change_request.group_sd_change_request_approver',
        ).user_ids
        for rec in self:
            if approvers:
                rec.message_subscribe(partner_ids=approvers.partner_id.ids)
                rec.message_post(
                    body=_(
                        'Change request %s requires your approval.',
                        rec.name,
                    ),
                    partner_ids=approvers.partner_id.ids,
                    message_type='notification',
                )

    # ================================================================
    #  Apply Changes
    # ================================================================

    def _has_header_changes(self):
        self.ensure_one()
        if self.new_payment_term_id != self.old_payment_term_id:
            return True
        if self.source_model == 'sale_order':
            if self.new_pricelist_id and self.new_pricelist_id != self.old_pricelist_id:
                return True
            if self.new_validity_date and self.new_validity_date != self.old_validity_date:
                return True
        if self.source_model == 'invoice':
            if self.new_invoice_date_due and self.new_invoice_date_due != self.old_invoice_date_due:
                return True
        return False

    def _apply_changes(self):
        self.ensure_one()
        if self.source_model == 'sale_order':
            self._apply_so_changes()
        elif self.source_model == 'invoice':
            self._apply_invoice_changes()
        self.write({'state': 'applied'})
        source = self.sale_order_id or self.invoice_id
        if source:
            source.message_post(
                body=_('Change request %s applied.', self.name),
            )

    # ── Sale Order ────────────────────────────────────────────────

    def _apply_so_changes(self):
        so = self.sale_order_id.sudo()

        # Header changes
        header_vals = {}
        if self.new_payment_term_id and self.new_payment_term_id != self.old_payment_term_id:
            header_vals['payment_term_id'] = self.new_payment_term_id.id
        if self.new_pricelist_id and self.new_pricelist_id != self.old_pricelist_id:
            header_vals['pricelist_id'] = self.new_pricelist_id.id
        if self.new_validity_date and self.new_validity_date != self.old_validity_date:
            header_vals['validity_date'] = self.new_validity_date
        if header_vals:
            so.write(header_vals)

        # Line changes
        for cr_line in self.change_request_line_ids.filtered('has_changes'):
            sol = cr_line.sale_order_line_id.sudo()
            vals = self._build_line_vals(cr_line, 'so')
            if vals:
                sol.write(vals)

    # ── Invoice ───────────────────────────────────────────────────

    def _apply_invoice_changes(self):
        invoice = self.invoice_id.sudo()

        # Header changes (only for draft invoices)
        if invoice.state == 'draft':
            header_vals = {}
            if self.new_payment_term_id and self.new_payment_term_id != self.old_payment_term_id:
                header_vals['payment_term_id'] = self.new_payment_term_id.id
            if self.new_invoice_date_due and self.new_invoice_date_due != self.old_invoice_date_due:
                header_vals['invoice_date_due'] = self.new_invoice_date_due
            if header_vals:
                invoice.write(header_vals)

        if invoice.state == 'draft':
            self._apply_invoice_direct(invoice)
        elif invoice.state == 'posted':
            self._apply_invoice_reversal(invoice)

    def _apply_invoice_direct(self, invoice):
        for cr_line in self.change_request_line_ids.filtered('has_changes'):
            aml = cr_line.invoice_line_id.sudo()
            vals = self._build_line_vals(cr_line, 'invoice')
            if vals:
                aml.write(vals)

    def _apply_invoice_reversal(self, invoice):
        self.ensure_one()

        # Create reversal via Odoo's built-in wizard
        reversal = self.env['account.move.reversal'].with_context(
            active_model='account.move',
            active_ids=invoice.ids,
        ).create({
            'date': fields.Date.today(),
            'reason': _('Change Request: %s', self.name),
            'journal_id': invoice.journal_id.id,
        })
        reversal.modify_moves()

        new_invoice = reversal.new_move_ids[:1]
        if not new_invoice:
            raise UserError(
                _('Failed to create new draft invoice from reversal.'),
            )

        # Apply header changes to the new draft
        header_vals = {}
        if self.new_payment_term_id and self.new_payment_term_id != self.old_payment_term_id:
            header_vals['payment_term_id'] = self.new_payment_term_id.id
        if self.new_invoice_date_due and self.new_invoice_date_due != self.old_invoice_date_due:
            header_vals['invoice_date_due'] = self.new_invoice_date_due
        if header_vals:
            new_invoice.write(header_vals)

        # Apply line changes
        for cr_line in self.change_request_line_ids.filtered('has_changes'):
            orig_aml = cr_line.invoice_line_id
            new_aml = new_invoice.invoice_line_ids.filtered(
                lambda l: l.product_id == orig_aml.product_id
                and l.sequence == orig_aml.sequence
            )[:1]
            if not new_aml:
                continue
            vals = self._build_line_vals(cr_line, 'invoice')
            if vals:
                new_aml.write(vals)

        # Store references
        credit_note = invoice.reversal_move_ids.filtered(
            lambda m: m.move_type == 'out_refund'
        )[:1]
        self.write({
            'credit_note_id': credit_note.id,
            'new_invoice_id': new_invoice.id,
        })

    # ── Shared line-val builder ───────────────────────────────────

    @staticmethod
    def _build_line_vals(cr_line, target):
        """Build write-values dict from a change-request line.

        *target* is ``'so'`` or ``'invoice'`` and controls which field
        names are emitted (e.g. product_uom_qty vs quantity).
        """
        vals = {}
        is_so = target == 'so'

        if cr_line.new_product_id != cr_line.old_product_id:
            vals['product_id'] = cr_line.new_product_id.id
        if cr_line.new_name != cr_line.old_name:
            vals['name'] = cr_line.new_name
        if cr_line.new_quantity != cr_line.old_quantity:
            vals['product_uom_qty' if is_so else 'quantity'] = cr_line.new_quantity
        if cr_line.new_price_unit != cr_line.old_price_unit:
            vals['price_unit'] = cr_line.new_price_unit
        if cr_line.new_discount != cr_line.old_discount:
            vals['discount'] = cr_line.new_discount
        new_tax_ids = cr_line.new_tax_ids.ids
        old_tax_ids = cr_line.old_tax_ids.ids
        if set(new_tax_ids) != set(old_tax_ids):
            vals['tax_ids'] = [
                (6, 0, new_tax_ids),
            ]
        return vals
