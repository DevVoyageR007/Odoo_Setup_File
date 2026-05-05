# -*- coding: utf-8 -*-
from odoo import _, models
from odoo.exceptions import UserError


class AccountMove(models.Model):
    """Extend account.move with credit limit checking on posting."""

    _inherit = 'account.move'

    def _post(self, soft=True):
        """Check credit limit before posting customer invoices."""
        for move in self.filtered(
            lambda m: m.move_type == 'out_invoice' and m.state == 'draft'
        ):
            partner = move.partner_id.commercial_partner_id

            # Skip if partner has no credit limit set
            if not partner.credit_limit or partner.credit_limit <= 0:
                continue

            # Credit hold — always blocks
            if partner.credit_hold:
                raise UserError(_(
                    'Partner "%(partner)s" is on Credit Hold.\n'
                    'No invoices can be posted until the hold is released.\n'
                    'Contact the Credit Manager for assistance.',
                    partner=partner.display_name,
                ))

            new_exposure = partner.total_credit_exposure + move.amount_total
            if new_exposure <= partner.credit_limit:
                continue

            # Credit limit exceeded — check bypass conditions
            has_commitment = (
                'commitment_note' in move._fields
                and move.commitment_note
            )
            is_credit_manager = self.env.user.has_group(
                'sd_core.group_sd_credit_manager',
            )

            if has_commitment:
                move.message_post(body=_(
                    'Credit limit bypassed via commitment: '
                    'Exposure %(exposure)s exceeds limit %(limit)s. '
                    'Commitment: %(note)s',
                    exposure=new_exposure,
                    limit=partner.credit_limit,
                    note=move.commitment_note,
                ))
            elif is_credit_manager:
                move.message_post(body=_(
                    'Credit limit override by Credit Manager: '
                    'Exposure %(exposure)s exceeds limit %(limit)s.',
                    exposure=new_exposure,
                    limit=partner.credit_limit,
                ))
            else:
                raise UserError(_(
                    'Credit limit exceeded for %(partner)s.\n\n'
                    'Credit Limit: %(limit)s BDT\n'
                    'Current Exposure: %(exposure)s BDT\n'
                    'This Invoice: %(invoice_amt)s BDT\n'
                    'New Total Exposure: %(new_exposure)s BDT\n\n'
                    'Add a commitment note or request approval from the Credit Manager.',
                    partner=partner.display_name,
                    limit=partner.credit_limit,
                    exposure=partner.total_credit_exposure,
                    invoice_amt=move.amount_total,
                    new_exposure=new_exposure,
                ))

        return super()._post(soft=soft)
