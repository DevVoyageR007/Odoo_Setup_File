{
    "name": "BD Bulk SMS (BulkSMS BD gateway)",
    "version": "19.0.1.0.0",
    "category": "Technical",
    "summary": "Send SMS via BulkSMS BD (bulksmsbd.net) HTTP API — standalone, does not depend on Odoo's native sms.api/IAP",
    "author": "1000FiX",
    "license": "LGPL-3",
    "depends": ["base_setup", "mail", "sms", "phone_validation"],
    "data": [
        "security/ir.model.access.csv",
        "views/res_config_settings_views.xml",
        "views/bd_bulk_sms_balance_wizard_views.xml",
        "views/bd_bulk_sms_send_wizard_views.xml",
    ],
    "installable": True,
    "application": False,
}
