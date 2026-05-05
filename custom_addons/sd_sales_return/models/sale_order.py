# -*- coding: utf-8 -*-

from odoo import api, fields, models, _


class SaleOrder(models.Model):
    """Extend sale.order with sales return smart button."""
    _inherit = 'sale.order'

    sales_return_count = fields.Integer(
        string='Returns', compute='_compute_sales_return_count',
    )

    def _compute_sales_return_count(self):
        for order in self:
            order.sales_return_count = self.env['sd.sales.return'].sudo().search_count([
                ('partner_id', 'child_of', order.partner_id.id),
                ('return_line_ids.sol_ids.order_id', '=', order.id),
            ])

    def action_view_sales_returns(self):
        self.ensure_one()
        returns = self.env['sd.sales.return'].sudo().search([
            ('return_line_ids.sol_ids.order_id', '=', self.id),
        ])
        action = self.env['ir.actions.actions']._for_xml_id(
            'sd_sales_return.action_sd_sales_return'
        )
        if len(returns) > 1:
            action['domain'] = [('id', 'in', returns.ids)]
        elif len(returns) == 1:
            action['views'] = [
                (self.env.ref('sd_sales_return.view_sd_sales_return_form').id, 'form')
            ]
            action['res_id'] = returns.id
        else:
            action = {'type': 'ir.actions.act_window_close'}
        return action
