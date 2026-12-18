from odoo import _, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    bd_bulk_sms_enabled = fields.Boolean(
        string="Enable SMS Sending (BulkSMS BD)",
        config_parameter="bd_bulk_sms.enabled",
    )
    bd_bulk_sms_provider = fields.Char(
        string="SMS Provider",
        default="bulk",
        config_parameter="bd_bulk_sms.provider",
        help="Free-text label only, e.g. 'bulk' — matches your SMS_PROVIDER value.",
    )
    bd_bulk_sms_from_number = fields.Char(
        string="SMS From Number",
        config_parameter="bd_bulk_sms.from_number",
        help="Matches your SMS_FROM value, kept for reference/reporting.",
    )
    bd_bulk_sms_bulksms_api_key = fields.Char(
        string="BulkSMS BD API Key",
        config_parameter="bd_bulk_sms.bulksms_api_key",
    )
    bd_bulk_sms_bulksms_sender_id = fields.Char(
        string="BulkSMS BD Sender ID",
        config_parameter="bd_bulk_sms.bulksms_sender_id",
    )
    bd_bulk_sms_company_active = fields.Boolean(
        string="Send all Odoo SMS via BulkSMS BD",
        related="company_id.bd_bulk_sms_active",
        readonly=False,
        help="Routes every SMS sent anywhere in Odoo (contacts, contracts,"
             " employees, reminders, ...) through this gateway instead of"
             " Odoo IAP.",
    )

    def action_test_connection(self):
        """Probe BulkSMS BD credentials and show the result as a toast."""
        res = self.env["bd.bulk.sms.gateway"].sudo().test_connection()
        if res["success"]:
            return {
                "type": "ir.actions.client",
                "tag": "display_notification",
                "params": {
                    "title": _("BD Bulk SMS — Connection successful"),
                    "message": _("Connected to BulkSMS BD. Balance: %s", res["balance"]),
                    "type": "success",
                    "sticky": False,
                },
            }
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("BD Bulk SMS — Connection failed"),
                "message": _("Error %(code)s: %(detail)s", code=res["code"], detail=res["detail"]),
                "type": "danger",
                "sticky": True,
            },
        }
