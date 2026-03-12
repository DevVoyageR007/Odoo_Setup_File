# -*- coding: utf-8 -*-
"""
Sequence Mixin - Add automatic sequence numbering to models.

This mixin adds automatic sequence numbering capabilities to models.
"""
from odoo import api, fields, models


class SequenceMixin(models.AbstractModel):
    """
    Mixin to add automatic sequence numbering to models.

    Usage:
        class MyModel(models.Model):
            _name = 'my.model'
            _inherit = ['sd.sequence.mixin']

            def _get_sequence_code(self):
                return 'my.model.sequence'
    """
    _name = 'sd.sequence.mixin'
    _description = 'Sequence Number Mixin'

    name = fields.Char(
        string='Number',
        required=True,
        copy=False,
        readonly=True,
        default='New',
        index=True,
        help='Unique document number',
    )

    
    def _get_sequence_code(self):
        """
        Override to return the sequence code.

        Returns:
            str: Sequence code (ir.sequence code)
        """
        return False

    def _get_sequence_date_field(self):
        """
        Override to return the date field name for sequence.

        Returns:
            str: Field name containing date for sequence
        """
        return 'create_date'

    @api.model_create_multi
    def create(self, vals_list):
        """Override create to generate sequence numbers."""
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                sequence_code = self._get_sequence_code()
                if sequence_code:
                    # Get date for sequence
                    date_field = self._get_sequence_date_field()
                    sequence_date = vals.get(date_field) or fields.Date.today()

                    vals['name'] = self.env['ir.sequence'].next_by_code(
                        sequence_code,
                        sequence_date=sequence_date,
                    ) or 'New'
        return super().create(vals_list)

    def _create_sequence(self, code, prefix, padding=5):
        """
        Create a new sequence.

        Args:
            code: Sequence code
            prefix: Sequence prefix
            padding: Number padding

        Returns:
            ir.sequence record
        """
        return self.env['ir.sequence'].sudo().create({
            'name': f'Smart Distribution - {code}',
            'code': code,
            'prefix': f'{prefix}%(y)s%(month)s-',
            'padding': padding,
            'company_id': self.env.company.id,
            'use_date_range': True,
        })