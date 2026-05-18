# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import UserError


class DiscountApproval(models.Model):
    """Discount approval request for sales orders."""

    _name = 'sd.discount.approval'
    _description = 'Discount Approval'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Reference',
        required=True,
        copy=False,
        readonly=True,
        default='New',
    )
    sale_order_id = fields.Many2one(
        'sale.order',
        string='Sales Order',
        required=True,
        ondelete='cascade',
        tracking=True,
        readonly=True,
    )
    partner_id = fields.Many2one(
        'res.partner',
        string='Customer',
        related='sale_order_id.partner_id',
        store=True,
    )
    zone_id = fields.Many2one(
        'sd.zone',
        string='Zone',
        related='partner_id.zone_id',
        store=True,
    )
    block_area_id = fields.Many2one(
        'sd.block.area',
        string='Block Area',
        related='partner_id.block_area_id',
        store=True,
    )
    company_id = fields.Many2one(
        'res.company',
        related='sale_order_id.company_id',
        store=True,
    )
    currency_id = fields.Many2one(
        'res.currency',
        related='sale_order_id.currency_id',
    )
    state = fields.Selection([
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('applied', 'Applied'),
        ('cancelled', 'Cancelled'),
        ('confirmed_without_discount', 'Continued Without Discount'),
    ], string='Status', default='pending', tracking=True, copy=False)
    discount_type = fields.Selection([
        ('per_line', 'Per Line'),
        ('global_percent', 'Global Discount (%)'),
        ('global_fixed', 'Fixed Amount'),
    ], string='Discount Type', required=True, tracking=True,
        readonly=True,
    )
    discount_percentage = fields.Float(
        string='Discount (%)',
        digits='Discount',
        tracking=True,
        readonly=True,
    )
    discount_amount = fields.Monetary(
        string='Discount Amount',
        readonly=True,
    )
    reason = fields.Text(
        string='Reason',
        readonly=True,
    )
    rejection_reason = fields.Text(
        string='Rejection Reason',
        readonly=True,
        copy=False,
    )
    requested_by_id = fields.Many2one(
        'res.users',
        string='Requested By',
        default=lambda self: self.env.user,
        readonly=True,
        tracking=True,
    )
    approved_by_id = fields.Many2one(
        'res.users',
        string='Approved By',
        readonly=True,
        copy=False,
    )
    approved_date = fields.Datetime(
        string='Approved On',
        readonly=True,
        copy=False,
    )
    approval_line_ids = fields.One2many(
        'sd.discount.approval.line',
        'approval_id',
        string='Approval Lines',
        readonly=True,
    )

    # === CRUD ===

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            so_id = vals.get('sale_order_id')
            if so_id:
                existing = self.search([
                    ('sale_order_id', '=', so_id),
                    ('state', 'in', ('pending', 'approved')),
                ], limit=1)
                if existing:
                    raise UserError(_(
                        'An active discount approval already exists for this '
                        'Sales Order (%s).',
                        existing.name,
                    ))
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.discount.approval'
                ) or 'New'
        return super().create(vals_list)

    def write(self, vals):
        # Allow state transitions with cleanup fields (rejection_reason,
        # approved_by_id, approved_date) on existing records.
        _allowed_with_state = {'rejection_reason', 'approved_by_id', 'approved_date'}
        if self.state and 'state' in vals:
            non_state_keys = {k for k in vals if k != 'state'}
            if non_state_keys - _allowed_with_state:
                raise UserError(_(
                    "You cannot modify this record. "
                    "Only state changes are allowed."
                ))
            return super().write(vals)
        return super().write(vals)

    # === Workflow Actions ===

    def action_approve(self):
        for rec in self:
            if rec.state != 'pending':
                raise UserError(_("Only pending requests can be approved."))
            if not self.env.user.has_group(
                'sd_discount_approval.group_sd_discount_approver'
            ):
                raise UserError(
                    _("Only Discount Approvers can approve discounts.")
                )
            rec.write({
                'state': 'approved',
                'approved_by_id': self.env.user.id,
                'approved_date': fields.Datetime.now(),
            })
            rec._apply_discount()

    def action_reject(self):
        self.ensure_one()
        return {
            'name': _('Rejection Reason'),
            'type': 'ir.actions.act_window',
            'res_model': 'sd.discount.reject.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_approval_id': self.id,
            },
        }

    def action_cancel(self):
        for rec in self:
            if rec.state == 'pending':
                rec.write({'state': 'cancelled'})

    def action_reset_to_pending(self):
        for rec in self:
            if rec.state not in ('rejected', 'cancelled'):
                raise UserError(
                    _("Only rejected or cancelled requests can be reset to pending.")
                )
        self.write({'state': 'pending', 'rejection_reason': False})

    # === Core Logic ===

    def _apply_discount(self):
        """Apply the approved discount to the sales order."""
        self.ensure_one()
        order = self.sale_order_id
        if self.discount_type == 'per_line':
            for line in self.approval_line_ids:
                target_line = line.sale_order_line_id
                if target_line.exists():
                    target_line.with_context(
                        discount_approval_bypass=True
                    ).write({'discount': line.requested_discount})
            self.write({'state': 'applied'})
        elif self.discount_type in ('global_percent', 'global_fixed'):
            self._apply_global_discount()
            self.write({'state': 'applied'})
        order.message_post(
            body=_("Discount approved and applied: %s", self.name),
            message_type='notification',
        )

    def _apply_global_discount(self):
        """Apply global discount by creating the discount lines on the SO."""
        self.ensure_one()
        DiscountWizard = self.env['sale.order.discount']
        wizard_vals = {
            'sale_order_id': self.sale_order_id.id,
            'discount_type': (
                'so_discount'
                if self.discount_type == 'global_percent'
                else 'amount'
            ),
            'discount_percentage': (
                self.discount_percentage / 100.0
                if self.discount_type == 'global_percent'
                else 0.0
            ),
            'discount_amount': (
                self.discount_amount
                if self.discount_type == 'global_fixed'
                else 0.0
            ),
        }
        wizard = DiscountWizard.sudo().create(wizard_vals)
        wizard.with_context(discount_approval_bypass=True).action_apply_discount()

    def _send_approval_notification(self):
        """Send notification to discount approvers."""
        self.ensure_one()
        approvers = self.env.ref(
            'sd_discount_approval.group_sd_discount_approver'
        ).user_ids
        if approvers:
            self.message_subscribe(partner_ids=approvers.partner_id.ids)
            self.message_post(
                body=_(
                    "Discount approval request %s requires your review.",
                    self.name,
                ),
                partner_ids=approvers.partner_id.ids,
                message_type='notification',
            )


class DiscountRejectWizard(models.TransientModel):
    """Wizard for collecting rejection reason."""

    _name = 'sd.discount.reject.wizard'
    _description = 'Discount Rejection Wizard'

    approval_id = fields.Many2one(
        'sd.discount.approval',
        string='Approval',
        required=True,
    )
    rejection_reason = fields.Text(
        string='Rejection Reason',
        required=True,
    )

    def action_reject(self):
        self.ensure_one()
        self.approval_id.write({
            'state': 'rejected',
            'rejection_reason': self.rejection_reason,
        })
        self.approval_id.sale_order_id.message_post(
            body=_(
                "Discount request %s was rejected. Reason: %s",
                self.approval_id.name,
                self.rejection_reason,
            ),
            message_type='notification',
        )
