# -*- coding: utf-8 -*-
from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    change_request_count = fields.Integer(
        string='Change Requests',
        compute='_compute_change_request_count',
    )

    def _compute_change_request_count(self):
        for order in self:
            order.change_request_count = self.env[
                'sd.change.request'
            ].sudo().search_count([
                ('sale_order_id', '=', order.id),
            ])

    def action_view_change_requests(self):
        self.ensure_one()
        requests = self.env['sd.change.request'].sudo().search([
            ('sale_order_id', '=', self.id),
        ])
        action = self.env['ir.actions.actions']._for_xml_id(
            'sd_change_request.action_sd_change_request',
        )
        if len(requests) > 1:
            action['domain'] = [('id', 'in', requests.ids)]
        elif len(requests) == 1:
            action['views'] = [(
                self.env.ref(
                    'sd_change_request.view_sd_change_request_form',
                ).id, 'form',
            )]
            action['res_id'] = requests.id
        else:
            action = {'type': 'ir.actions.act_window_close'}
        return action
