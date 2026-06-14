# -*- coding: utf-8 -*-

from odoo import Command, _
from odoo import api, fields, models
from odoo.exceptions import UserError


class SalesReturn(models.Model):
    """Sales Return — tracks customer product returns with approval workflow."""
    _name = 'sd.sales.return'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Sales Return'
    _order = 'id desc'

    name = fields.Char(
        string='Reference', required=True, copy=False,
        readonly=True, default='New',
    )
    partner_id = fields.Many2one(
        'res.partner', string='Customer',
        required=True, tracking=True,
    )
    date = fields.Date(
        string='Date', default=fields.Date.context_today,
    )
    return_reason = fields.Selection([
        ('damaged', 'Damaged Goods'),
        ('wrong_product', 'Wrong Product'),
        ('expired', 'Expired'),
        ('customer_complaint', 'Customer Complaint'),
        ('pricing_issue', 'Pricing Issue'),
        ('other', 'Other'),
    ], string='Return Reason', tracking=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True, copy=False)
    return_line_ids = fields.One2many(
        'sd.sales.return.line', 'sales_return_id', string='Return Lines',
    )
    picking_ids = fields.One2many(
        'stock.picking', string='Return Pickings', compute='_compute_picking_ids',
    )
    picking_count = fields.Integer(compute='_compute_picking_ids')
    credit_note_id = fields.Many2one(
        'account.move', string='Credit Note',
        readonly=True, copy=False,
        domain="[('move_type', '=', 'out_refund')]",
    )
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company,
    )
    currency_id = fields.Many2one(
        'res.currency', string='Currency',
        default=lambda self: self.env.company.currency_id,
    )
    notes = fields.Text(string='Notes')
    rejection_reason = fields.Text(
        string='Rejection Reason', readonly=True, copy=False,
    )
    requested_by_id = fields.Many2one(
        'res.users', string='Requested By',
        default=lambda self: self.env.user, readonly=True, tracking=True,
    )
    approved_by_id = fields.Many2one(
        'res.users', string='Approved By', readonly=True, copy=False,
    )
    approved_date = fields.Datetime(
        string='Approved Date', readonly=True, copy=False,
    )
    amount_total = fields.Monetary(
        string='Total', compute='_compute_amount_total',
        currency_field='currency_id', store=True,
    )

    # ── Computed ──────────────────────────────────────────────

    @api.depends('return_line_ids.subtotal')
    def _compute_amount_total(self):
        for rec in self:
            rec.amount_total = sum(line.subtotal for line in rec.return_line_ids)

    def _compute_picking_ids(self):
        for rec in self:
            pickings = self.env['stock.picking'].search([
                ('origin', 'ilike', rec.name),
                ('picking_type_id.code', '=', 'incoming'),
            ])
            rec.picking_ids = pickings
            rec.picking_count = len(pickings)

    # ── CRUD ──────────────────────────────────────────────────

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'sd.sales.return'
                ) or 'New'
        return super().create(vals_list)

    def write(self, vals):
        for rec in self:
            if rec.state not in ('draft',) and 'state' not in vals:
                allowed = {'message_main_attachment_id'}
                if not all(k in allowed for k in vals.keys()):
                    raise UserError(
                        _("You cannot modify a return in '%s' state.", rec.state)
                    )
        return super().write(vals)

    # ── UI Methods (for OWL component) ───────────────────────

    @api.model
    def get_customers_with_orders(self):
        """Return customers who have confirmed sale orders with deliveries."""
        so_partner_ids = self.env['sale.order'].search([
            ('state', 'in', ['sale', 'done']),
        ]).mapped('partner_id')
        # Get unique commercial partners
        partners = self.env['res.partner'].search([
            ('id', 'child_of', so_partner_ids.ids),
            ('customer_rank', '>', 0),
        ])
        return [
            {'id': p.id, 'name': p.display_name}
            for p in partners.sorted('name')
        ]

    @api.model
    def get_return_block_stats(self):
        """Return sales return statistics grouped by partner block."""
        today = fields.Date.context_today(self)
        domain_today = [('date', '=', today)]
        domain_pending = [('state', '=', 'pending')]
        domain_all = [('state', 'not in', ('draft', 'cancelled'))]

        returns_today = self.search(domain_today)
        returns_pending = self.search(domain_pending)
        returns_all = self.search(domain_all)

        today_count = len(returns_today)
        today_amount = sum(returns_today.mapped('amount_total'))
        pending_count = len(returns_pending)
        total_count = len(returns_all)
        total_amount = sum(returns_all.mapped('amount_total'))

        # Block breakdown for today
        block_stats = {}
        for ret in returns_today:
            block = ret.partner_id.block_area_id
            key = block.id if block else 0
            label = block.name if block else 'No Block'
            if key not in block_stats:
                block_stats[key] = {'name': label, 'count': 0, 'amount': 0}
            block_stats[key]['count'] += 1
            block_stats[key]['amount'] += ret.amount_total

        # Block breakdown for pending
        pending_block_stats = {}
        for ret in returns_pending:
            block = ret.partner_id.block_area_id
            key = block.id if block else 0
            label = block.name if block else 'No Block'
            if key not in pending_block_stats:
                pending_block_stats[key] = {'name': label, 'count': 0, 'amount': 0}
            pending_block_stats[key]['count'] += 1
            pending_block_stats[key]['amount'] += ret.amount_total

        return {
            'today_count': today_count,
            'today_amount': today_amount,
            'pending_count': pending_count,
            'pending_amount': sum(returns_pending.mapped('amount_total')),
            'total_count': total_count,
            'total_amount': total_amount,
            'block_today': list(block_stats.values()),
            'block_pending': list(pending_block_stats.values()),
        }

    @api.model
    def get_monthly_return_chart(self):
        """Return last 12 months of return qty and amount for chart."""
        from dateutil.relativedelta import relativedelta
        today = fields.Date.context_today(self)
        months = []
        for i in range(11, -1, -1):
            dt = today - relativedelta(months=i)
            months.append({
                'key': dt.strftime('%Y-%m'),
                'label': dt.strftime('%b %Y'),
            })

        returns = self.search([
            ('state', 'not in', ('draft', 'cancelled')),
        ])

        month_data = {}
        for ret in returns:
            if not ret.date:
                continue
            key = ret.date.strftime('%Y-%m')
            if key not in month_data:
                month_data[key] = {'qty': 0, 'amount': 0, 'count': 0}
            month_data[key]['count'] += 1
            month_data[key]['amount'] += ret.amount_total
            for line in ret.return_line_ids:
                month_data[key]['qty'] += line.qty_returned

        result = []
        for m in months:
            data = month_data.get(m['key'], {'qty': 0, 'amount': 0, 'count': 0})
            result.append({
                'label': m['label'],
                'qty': data['qty'],
                'amount': data['amount'],
                'count': data['count'],
            })
        return result

    @api.model
    def get_sold_products(self, partner_id):
        """Get all products sold and delivered to a customer."""
        sale_orders = self.env['sale.order'].search([
            ('partner_id', 'child_of', partner_id),
            ('state', 'in', ['sale', 'done']),
        ])
        if not sale_orders:
            return []

        product_data = {}
        for sol in sale_orders.order_line.filtered(
            lambda l: not l.display_type and l.product_id.type == 'consu'
        ):
            returned_qty = 0.0
            for move in sol.move_ids.filtered(
                lambda m: m.origin_returned_move_id
                and m.state == 'done'
                and m.to_refund
            ):
                returned_qty += move.product_uom_qty

            returnable = sol.qty_delivered - returned_qty
            if returnable <= 0:
                continue

            pid = sol.product_id.id
            if pid in product_data:
                product_data[pid]['qty_delivered'] += returnable
                product_data[pid]['qty_invoiced'] += sol.qty_invoiced
                product_data[pid]['sol_ids'].append(sol.id)
            else:
                product_data[pid] = {
                    'product_id': sol.product_id.id,
                    'product_name': sol.product_id.display_name,
                    'default_code': sol.product_id.default_code or '',
                    'qty_delivered': returnable,
                    'qty_invoiced': sol.qty_invoiced,
                    'price_unit': sol.price_unit,
                    'product_uom_id': sol.product_uom_id.id,
                    'sol_ids': [sol.id],
                }

        return sorted(
            product_data.values(),
            key=lambda x: x['product_name'],
        )

    @api.model
    def create_from_ui(self, partner_id, lines, return_reason=False, notes=False):
        """Create a sales return from the OWL form."""
        if not lines:
            raise UserError(_("No return lines provided."))

        line_vals = []
        for line in lines:
            line_vals.append((0, 0, {
                'product_id': line['product_id'],
                'qty_delivered': line['qty_delivered'],
                'qty_returned': line['qty_returned'],
                'qty_invoiced': line.get('qty_invoiced', 0),
                'price_unit': line['price_unit'],
                'product_uom_id': line.get('product_uom_id'),
                'sol_ids': [(6, 0, line.get('sol_ids', []))],
            }))

        return_record = self.create({
            'partner_id': partner_id,
            'return_reason': return_reason or 'other',
            'notes': notes or '',
            'return_line_ids': line_vals,
            'state': 'pending',
        })
        return_record._send_approval_notification()
        return return_record.id

    # ── Onchange ──────────────────────────────────────────────

    @api.onchange('partner_id')
    def _onchange_partner_id(self):
        self.return_line_ids = [(5, 0, 0)]
        if not self.partner_id:
            return
        # Find all confirmed/done SOs for this customer
        sale_orders = self.env['sale.order'].search([
            ('partner_id', 'child_of', self.partner_id.id),
            ('state', 'in', ['sale', 'done']),
        ])
        if not sale_orders:
            return

        # Aggregate products across all SOs
        product_data = {}
        for sol in sale_orders.order_line.filtered(
            lambda l: not l.display_type and l.product_id.type == 'consu'
        ):
            # Calculate already returned qty
            returned_qty = 0.0
            for move in sol.move_ids.filtered(
                lambda m: m.origin_returned_move_id
                and m.state == 'done'
                and m.to_refund
            ):
                returned_qty += move.product_uom_qty

            returnable = sol.qty_delivered - returned_qty
            if returnable <= 0:
                continue

            pid = sol.product_id.id
            if pid in product_data:
                product_data[pid]['qty_delivered'] += returnable
                product_data[pid]['qty_invoiced'] += sol.qty_invoiced
                product_data[pid]['sol_ids'].append(sol.id)
            else:
                product_data[pid] = {
                    'product_id': sol.product_id.id,
                    'qty_delivered': returnable,
                    'qty_invoiced': sol.qty_invoiced,
                    'price_unit': sol.price_unit,
                    'product_uom_id': sol.product_uom_id.id,
                    'sol_ids': [sol.id],
                }

        lines_vals = []
        for pid, data in sorted(
            product_data.items(),
            key=lambda x: self.env['product.product'].browse(x[0]).display_name or ''
        ):
            lines_vals.append((0, 0, {
                'product_id': data['product_id'],
                'qty_delivered': data['qty_delivered'],
                'qty_returned': 0.0,
                'qty_invoiced': data['qty_invoiced'],
                'price_unit': data['price_unit'],
                'product_uom_id': data['product_uom_id'],
                'sol_ids': [(6, 0, data['sol_ids'])],
            }))
        self.return_line_ids = lines_vals

    # ── Workflow Actions ──────────────────────────────────────

    def action_submit(self):
        for rec in self:
            if not rec.return_line_ids.filtered(lambda l: l.qty_returned > 0):
                raise UserError(
                    _("Please enter a return quantity for at least one product.")
                )
            for line in rec.return_line_ids:
                if line.qty_returned > line.qty_delivered:
                    raise UserError(
                        _(
                            "Return quantity for '%s' cannot exceed delivered quantity.",
                            line.product_id.display_name,
                        )
                    )
        self.write({'state': 'pending'})
        self._send_approval_notification()

    def action_approve(self):
        self.ensure_one()
        if not self.env.user.has_group(
            'sd_sales_return.group_sd_sales_return_approver'
        ):
            raise UserError(_("Only a Sales Return Approver can approve returns."))
        self.write({
            'state': 'approved',
            'approved_by_id': self.env.user.id,
            'approved_date': fields.Datetime.now(),
        })
        self._process_return()

    def action_reject(self):
        self.ensure_one()
        return {
            'name': _('Reject Sales Return'),
            'type': 'ir.actions.act_window',
            'view_mode': 'form',
            'res_model': 'sd.sales.return.reject.wizard',
            'target': 'new',
            'context': {'default_sales_return_id': self.id},
        }

    def action_cancel(self):
        for rec in self:
            if rec.state not in ('draft', 'pending'):
                raise UserError(
                    _("You can only cancel a return in Draft or Pending state.")
                )
        self.write({'state': 'cancelled'})

    def action_reset_to_draft(self):
        for rec in self:
            if rec.state != 'rejected':
                raise UserError(_("You can only reset a rejected return to draft."))
        self.write({'state': 'draft', 'rejection_reason': False})

    # ── Core Processing ───────────────────────────────────────

    def _process_return(self):
        """Create stock return pickings and credit note on approval."""
        self.ensure_one()
        return_pickings = self._create_stock_returns()
        credit_note = self._create_credit_note()
        self.write({
            'credit_note_id': credit_note.id,
            'state': 'done',
        })
        # Post messages on affected sale orders
        affected_sos = self.env['sale.order'].search([
            ('id', 'in', self.return_line_ids.mapped('sol_ids.order_id').ids),
        ])
        for so in affected_sos:
            so.message_post(
                body=_(
                    "Sales return %s processed.<br/>Credit note: %s",
                    self.name, credit_note.name,
                ),
                message_type='notification',
            )

    def _create_stock_returns(self):
        """Create return pickings grouped by original delivery picking."""
        self.ensure_one()
        return_pickings = self.env['stock.picking']

        for line in self.return_line_ids.filtered(lambda l: l.qty_returned > 0):
            sol_ids = line.sol_ids
            if not sol_ids:
                continue

            # Find done delivery moves for these SOLs
            delivery_moves = self.env['stock.move'].search([
                ('sale_line_id', 'in', sol_ids.ids),
                ('state', '=', 'done'),
                ('picking_id.picking_type_id.code', '=', 'outgoing'),
            ])

            if not delivery_moves:
                raise UserError(
                    _("No delivery found for product '%s'.",
                      line.product_id.display_name)
                )

            # Group by picking, distribute qty
            # Use the most recent picking first
            remaining_qty = line.qty_returned
            for move in delivery_moves.sorted('date', reverse=True):
                if remaining_qty <= 0:
                    break
                # Available qty to return from this move
                already_returned = sum(
                    ret_move.product_uom_qty
                    for ret_move in move.returned_move_ids.filtered(
                        lambda m: m.state == 'done' and m.to_refund
                    )
                )
                available = move.product_uom_qty - already_returned
                if available <= 0:
                    continue
                qty_for_move = min(remaining_qty, available)

                picking = move.picking_id
                return_picking = self._create_return_for_move(
                    picking, move, qty_for_move, line
                )
                if return_picking:
                    return_pickings |= return_picking
                remaining_qty -= qty_for_move

        return return_pickings

    def _create_return_for_move(self, picking, stock_move, qty, return_line):
        """Create a return picking for a single move."""
        # Unreserve destination moves
        stock_move.move_dest_ids.filtered(
            lambda m: m.state not in ('done', 'cancel')
        )._do_unreserve()

        return_type = picking.picking_type_id.return_picking_type_id
        if return_type and return_type.code == 'incoming':
            location_dest = return_type.default_location_dest_id
        else:
            location_dest = picking.location_id

        # Check if a return picking already exists for this SR + original picking
        existing = self.env['stock.picking'].search([
            ('origin', 'ilike', self.name),
            ('return_id', '=', picking.id),
            ('state', '=', 'assigned'),
        ], limit=1)

        if existing:
            new_picking = existing
        else:
            new_picking_vals = {
                'move_ids': [],
                'picking_type_id': return_type.id if return_type else picking.picking_type_id.id,
                'state': 'draft',
                'return_id': picking.id,
                'origin': _(
                    "Return of %(picking)s (SR: %(ref)s)",
                    picking=picking.name, ref=self.name,
                ),
                'location_id': picking.location_dest_id.id,
                'location_dest_id': location_dest.id,
            }
            new_picking = picking.copy(new_picking_vals)
            new_picking.user_id = False

        move_vals = {
            'product_id': stock_move.product_id.id,
            'product_uom_qty': qty,
            'product_uom': return_line.product_uom_id.id or stock_move.product_uom.id,
            'picking_id': new_picking.id,
            'state': 'draft',
            'date': fields.Datetime.now(),
            'location_id': picking.location_dest_id.id,
            'location_dest_id': location_dest.id,
            'location_final_id': False,
            'picking_type_id': new_picking.picking_type_id.id,
            'warehouse_id': new_picking.picking_type_id.warehouse_id.id,
            'origin_returned_move_id': stock_move.id,
            'procure_method': 'make_to_stock',
            'to_refund': True,
            'sale_line_id': stock_move.sale_line_id.id,
        }
        if new_picking.picking_type_id.code == 'outgoing':
            move_vals['partner_id'] = picking.partner_id.id

        new_return_move = stock_move.copy(move_vals)

        move_orig_to_link = stock_move.move_dest_ids.returned_move_ids
        move_orig_to_link |= stock_move
        move_orig_to_link |= stock_move.move_dest_ids.filtered(
            lambda m: m.state not in ('cancel')
        ).move_orig_ids.filtered(lambda m: m.state not in ('cancel'))

        move_dest_to_link = stock_move.move_orig_ids.returned_move_ids
        move_dest_to_link |= stock_move.move_orig_ids.returned_move_ids.move_orig_ids.filtered(
            lambda m: m.state not in ('cancel')
        ).move_dest_ids.filtered(lambda m: m.state not in ('cancel'))

        new_return_move.write({
            'move_orig_ids': [Command.link(m.id) for m in move_orig_to_link],
            'move_dest_ids': [Command.link(m.id) for m in move_dest_to_link],
        })

        new_picking.action_confirm()
        new_picking.action_assign()

        if not existing:
            new_picking.message_post_with_source(
                'mail.message_origin_link',
                render_values={'self': new_picking, 'origin': picking},
                subtype_xmlid='mail.mt_note',
            )

        return new_picking

    def _create_credit_note(self):
        """Create a draft credit note for all returned items."""
        self.ensure_one()

        # Group lines by SO for the credit note
        so_to_lines = {}
        for line in self.return_line_ids.filtered(lambda l: l.qty_returned > 0):
            sol = line.sol_ids[:1]  # Use first SOL for price/tax info
            if sol:
                so = sol.order_id
                so_to_lines.setdefault(so, []).append((line, sol))

        if not so_to_lines:
            raise UserError(_("No return lines with quantities."))

        # Create one credit note covering all SOs
        invoice_line_vals = []
        primary_so = list(so_to_lines.keys())[0]
        for so, line_pairs in so_to_lines.items():
            for line, sol in line_pairs:
                invoice_line_vals.append((0, 0, {
                    'display_type': 'product',
                    'sequence': sol.sequence,
                    'name': _("Return: %s (SO: %s)", sol.product_id.display_name, so.name),
                    'product_id': sol.product_id.id,
                    'product_uom_id': line.product_uom_id.id or sol.product_uom.id,
                    'quantity': line.qty_returned,
                    'discount': sol.discount,
                    'price_unit': line.price_unit,
                    'tax_ids': [(6, 0, sol.tax_ids.ids)],
                    'sale_line_ids': [(4, sol.id)],
                }))

        if not invoice_line_vals:
            raise UserError(_("No invoice lines to create."))

        # Find posted invoice from primary SO
        original_invoice = primary_so.invoice_ids.filtered(
            lambda inv: inv.move_type == 'out_invoice' and inv.state == 'posted'
        )[:1]

        ref = _("Sales Return: %s", self.name)
        credit_vals = {
            'move_type': 'out_refund',
            'partner_id': self.partner_id.id,
            'currency_id': primary_so.currency_id.id,
            'company_id': self.company_id.id,
            'invoice_origin': ", ".join(so.name for so in so_to_lines.keys()),
            'ref': ref,
            'narration': _("Sales Return %s\nReason: %s",
                           self.name, self.return_reason or ''),
            'invoice_user_id': primary_so.user_id.id,
            'invoice_line_ids': invoice_line_vals,
        }
        if original_invoice:
            credit_vals['reversed_entry_id'] = original_invoice.id

        journal = self.env['account.journal'].sudo().search([
            ('company_id', '=', self.company_id.id),
            ('type', '=', 'sale'),
        ], limit=1)
        if journal:
            credit_vals['journal_id'] = journal.id

        credit_note = self.env['account.move'].sudo().with_context(
            default_move_type='out_refund',
        ).create(credit_vals)

        return credit_note

    # ── Notifications ─────────────────────────────────────────

    def _send_approval_notification(self):
        for rec in self:
            approvers = self.env.ref(
                'sd_sales_return.group_sd_sales_return_approver'
            ).user_ids
            if approvers:
                rec.message_subscribe(partner_ids=approvers.partner_id.ids)
                rec.message_post(
                    body=_("Sales return %s requires your approval.", rec.name),
                    partner_ids=approvers.partner_id.ids,
                    message_type='notification',
                )

    # ── Smart Buttons ─────────────────────────────────────────

    def action_view_return_pickings(self):
        self.ensure_one()
        pickings = self.picking_ids
        action = self.env['ir.actions.actions']._for_xml_id('stock.action_picking_tree_all')
        if len(pickings) > 1:
            action['domain'] = [('id', 'in', pickings.ids)]
        elif len(pickings) == 1:
            action['views'] = [(False, 'form')]
            action['res_id'] = pickings.id
        else:
            action = {'type': 'ir.actions.act_window_close'}
        return action

    def action_view_credit_note(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Credit Note'),
            'view_mode': 'form',
            'res_model': 'account.move',
            'res_id': self.credit_note_id.id,
            'context': {'default_move_type': 'out_refund'},
        }
