# -*- coding: utf-8 -*-
from odoo import _, api, fields, models


class CreditPolicyLine(models.Model):
    """Follow-up level within a credit control policy."""

    _name = 'sd.credit.policy.line'
    _description = 'Credit Policy Follow-up Level'
    _order = 'policy_id, level'

    policy_id = fields.Many2one(
        'sd.credit.policy',
        string='Policy',
        required=True,
        ondelete='cascade',
        index=True,
    )
    level = fields.Integer(
        string='Level',
        required=True,
        help='Follow-up level number (1 = first reminder)',
    )
    name = fields.Char(
        string='Description',
        required=True,
    )
    days_overdue = fields.Integer(
        string='Days Overdue',
        required=True,
        help='Number of days after invoice due date to trigger this level',
    )
    channel = fields.Selection(
        [
            ('email', 'Email'),
            ('letter', 'Letter'),
            ('phone', 'Phone Call'),
            ('manual', 'Manual Action'),
        ],
        string='Channel',
        default='email',
        required=True,
    )
    email_template_id = fields.Many2one(
        'mail.template',
        string='Email Template',
        domain="[('model', '=', 'account.move')]",
        help='Email template to send at this follow-up level',
    )
    block_sales = fields.Boolean(
        string='Block Sales',
        default=False,
        help='If checked, sales orders will be blocked at this level',
    )
    notes = fields.Text(
        string='Instructions',
        help='Internal instructions for the credit controller',
    )
    company_id = fields.Many2one(
        related='policy_id.company_id',
    )