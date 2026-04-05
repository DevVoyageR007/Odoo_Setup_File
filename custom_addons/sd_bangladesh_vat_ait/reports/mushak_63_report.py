# -*- coding: utf-8 -*-
from odoo import models


class Mushak63Report(models.AbstractModel):
    """QWeb report for Mushak 6.3 VAT Challan."""

    _name = 'report.sd_bangladesh_vat_ait.report_mushak_63_document'
    _description = 'Mushak 6.3 Report'

    def _get_report_values(self, docids, data=None):
        """Return report values for Mushak 6.3 document.

        :param docids: list of sd.mushak.6.3 record ids
        :param data: optional data dict
        :return: dict of report values
        """
        docs = self.env['sd.mushak.6.3'].browse(docids)
        return {
            'doc_ids': docids,
            'doc_model': 'sd.mushak.6.3',
            'docs': docs,
        }