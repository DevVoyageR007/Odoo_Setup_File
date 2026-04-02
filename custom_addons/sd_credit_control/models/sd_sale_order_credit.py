# -*- coding: utf-8 -*-
from odoo import _, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    """Extend sale order with credit limit checking on confirmation."""

    _inherit = 'sale.order'

    def action_confirm(self):
        """Check credit limit and hold status before confirming the sales order."""
        for order in self:
            partner = order.partner_id.commercial_partner_id

            if partner.credit_hold:
                raise UserError(_(
                    'Partner "%(partner)s" is on Credit Hold.\n'
                    'No new sales orders can be confirmed until the hold is released.\n'
                    'Contact the Credit Manager for assistance.',
                    partner=partner.display_name,
                ))

            if partner.credit_limit and partner.credit_limit > 0:
                new_exposure = partner.total_credit_exposure + order.amount_total
                if new_exposure > partner.credit_limit:
                    is_credit_manager = self.env.user.has_group(
                        'sd_core.group_sd_credit_manager',
                    )
                    if not is_credit_manager:
                        raise UserError(_(
                            'Credit limit exceeded for %(partner)s.\n\n'
                            'Credit Limit: %(limit)s BDT\n'
                            'Current Exposure: %(exposure)s BDT\n'
                            'This Order: %(order_amt)s BDT\n'
                            'New Total Exposure: %(new_exposure)s BDT\n\n'
                            'Please request credit approval from the Credit Manager.',
                            partner=partner.display_name,
                            limit=partner.credit_limit,
                            exposure=partner.total_credit_exposure,
                            order_amt=order.amount_total,
                            new_exposure=new_exposure,
                        ))
                    order.message_post(
                        body=_(
                            'Credit limit override by Credit Manager: '
                            'Exposure %(exposure)s exceeds limit %(limit)s.',
                            exposure=new_exposure,
                            limit=partner.credit_limit,
                        ),
                    )

        return super().action_confirm()