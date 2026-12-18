from odoo import fields, models

from odoo.addons.bd_bulk_sms.tools.bd_bulk_sms_api import SmsApiBulkSms


class ResCompany(models.Model):
    _inherit = 'res.company'

    bd_bulk_sms_active = fields.Boolean(
        string="Send SMS via BulkSMS BD",
        help="When enabled, every SMS sent anywhere in Odoo (contacts, contracts,"
             " employees, automated reminders, ...) is delivered through the"
             " BulkSMS BD gateway configured in Settings > BD Bulk SMS instead"
             " of Odoo IAP.",
    )

    def _get_sms_api_class(self):
        self.ensure_one()
        if self.bd_bulk_sms_active:
            return SmsApiBulkSms
        return super()._get_sms_api_class()
