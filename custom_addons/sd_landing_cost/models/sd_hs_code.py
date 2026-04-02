# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class HsCode(models.Model):
    """Harmonized System Code with Bangladesh customs duty rates."""

    _name = 'sd.hs.code'
    _description = 'HS Code (Harmonized System)'
    _order = 'code'
    _rec_names_search = ['code', 'name']

    code = fields.Char(
        string='HS Code',
        required=True,
        size=12,
        help='Harmonized System code (e.g., 3304.99.00)',
    )
    name = fields.Char(
        string='Description',
        required=True,
        translate=True,
    )
    chapter = fields.Char(
        string='Chapter',
        compute='_compute_chapter',
        store=True,
        help='First 2 digits of HS code',
    )
    parent_hs_code_id = fields.Many2one(
        'sd.hs.code',
        string='Parent HS Code',
        help='Parent HS code for hierarchical classification',
    )
    product_category_id = fields.Many2one(
        'product.category',
        string='Product Category',
        help='Default product category for this HS code',
    )

    # ── Bangladesh Duty Rates ──────────────────────────────────────
    customs_duty_rate = fields.Float(
        string='CD Rate (%)',
        default=25.0,
        digits=(5, 2),
        help='Customs Duty percentage rate',
    )
    regulatory_duty_rate = fields.Float(
        string='RD Rate (%)',
        default=0.0,
        digits=(5, 2),
        help='Regulatory Duty percentage rate',
    )
    supplementary_duty_rate = fields.Float(
        string='SD Rate (%)',
        default=0.0,
        digits=(5, 2),
        help='Supplementary Duty percentage rate (luxury items)',
    )
    advance_tax_rate = fields.Float(
        string='AT Rate (%)',
        default=5.0,
        digits=(5, 2),
        help='Advance Tax percentage rate',
    )
    ait_rate = fields.Float(
        string='AIT Rate (%)',
        default=5.0,
        digits=(5, 2),
        help='Advance Income Tax percentage rate',
    )
    vat_rate = fields.Float(
        string='VAT Rate (%)',
        default=15.0,
        digits=(5, 2),
        help='Import VAT percentage rate',
    )

    # ── Additional Info ────────────────────────────────────────────
    is_active = fields.Boolean(
        string='Active',
        default=True,
    )
    notes = fields.Text(
        string='Notes',
    )
    company_id = fields.Many2one(
        'res.company',
        string='Company',
        default=lambda self: self.env.company,
    )

    @api.depends('code')
    def _compute_chapter(self):
        """Extract chapter (first 2 digits) from HS code."""
        for rec in self:
            rec.chapter = rec.code[:2] if rec.code else False

    @api.constrains('code')
    def _check_code_unique(self):
        """Ensure HS Code is unique."""
        for rec in self:
            duplicate = self.search([
                ('code', '=', rec.code),
                ('id', '!=', rec.id),
            ], limit=1)
            if duplicate:
                raise ValidationError(
                    _('HS Code must be unique. Code %(code)s already exists.',
                      code=rec.code)
                )

    @api.constrains('customs_duty_rate', 'regulatory_duty_rate',
                    'supplementary_duty_rate', 'advance_tax_rate',
                    'ait_rate', 'vat_rate')
    def _check_duty_rates(self):
        """Validate that all duty rates are between 0 and 100."""
        for rec in self:
            rate_fields = {
                'Customs Duty': rec.customs_duty_rate,
                'Regulatory Duty': rec.regulatory_duty_rate,
                'Supplementary Duty': rec.supplementary_duty_rate,
                'Advance Tax': rec.advance_tax_rate,
                'AIT': rec.ait_rate,
                'VAT': rec.vat_rate,
            }
            for name, rate in rate_fields.items():
                if not 0 <= rate <= 100:
                    raise ValidationError(
                        _('%(name)s rate must be between 0 and 100.', name=name)
                    )

    def name_get(self):
        """Display HS code with description."""
        result = []
        for rec in self:
            result.append((rec.id, f'[{rec.code}] {rec.name}'))
        return result

    @api.model
    def _name_search(self, name='', args=None, operator='ilike', limit=100,
                     name_get_uid=None):
        """Search by code or description."""
        args = args or []
        if name:
            args = ['|', ('code', operator, name)] + args
        return super()._name_search(name, args, operator, limit, name_get_uid)