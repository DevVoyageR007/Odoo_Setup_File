import logging

from odoo.addons.sms.tools.sms_api import SmsApiBase
from odoo.tools.translate import _

_logger = logging.getLogger(__name__)

# BulkSMS BD response_code -> Odoo provider state understood by
# SmsApiBulkSms.PROVIDER_TO_SMS_FAILURE_TYPE (codes not listed here, e.g.
# 1004 SPAM / 1012 Bengali masking, fall back to the generic 'unknown').
BULKSMSBD_CODE_TO_STATE = {
    "1001": "wrong_number_format",
    "1007": "sms_credit",
    "1010": "sms_acc",
    "1011": "sms_acc",
    "1018": "sms_acc",
    "1031": "sms_acc",
    "1003": "server_error",
    "1005": "server_error",
    "1006": "server_error",
    "1020": "server_error",
    "1021": "server_error",
    "1002": "server_error",
    "1013": "server_error",
    "1014": "server_error",
    "1015": "server_error",
    "1016": "server_error",
    "1017": "server_error",
    "1019": "server_error",
}

# Internal gateway result codes (bd.bulk.sms.gateway.send_sms) -> provider state
_INTERNAL_CODE_TO_STATE = {
    "http_error": "server_error",
    "html_response": "server_error",
    "disabled": "server_error",
    "config_error": "server_error",
    "unknown": "unknown",
}


class SmsApiBulkSms(SmsApiBase):
    """BulkSMS BD provider for Odoo's native SMS framework.

    Instantiated per company through ``res.company._get_sms_api_class()``
    when the company routes SMS through the BulkSMS BD gateway. This makes
    every SMS sent anywhere in Odoo (contacts, contracts, employees, ...)
    go through bulksmsbd.net instead of Odoo IAP — no core addon edits.
    """

    PROVIDER_TO_SMS_FAILURE_TYPE = SmsApiBase.PROVIDER_TO_SMS_FAILURE_TYPE | {
        'sms_credit': 'sms_credit',
        'sms_acc': 'sms_acc',
    }

    def _send_sms_batch(self, messages, delivery_reports_url=False):
        """Send SMS through BulkSMS BD.

        Implements the core contract: one result dict per number, matched
        back to sms.sms records by uuid. Never raises — an exception would
        mark the WHOLE batch as server_error in core ``_send_with_api``.
        """
        gateway = self.env['bd.bulk.sms.gateway'].sudo()
        results = []
        for message in messages:
            content = message.get('content') or ''
            for number_info in message.get('numbers', []):
                uuid = number_info.get('uuid')
                number = number_info.get('number') or ''
                if not number:
                    results.append({
                        'uuid': uuid,
                        'state': 'sms_number_missing',
                        'failure_reason': _('No phone number provided'),
                    })
                    continue
                try:
                    res = gateway.send_sms(number, content)
                except Exception as exc:  # noqa: BLE001 - contract: fold into result
                    _logger.exception("bd_bulk_sms: unexpected error sending to %s", number)
                    results.append({
                        'uuid': uuid,
                        'state': 'server_error',
                        'failure_reason': str(exc),
                    })
                    continue

                code = str(res.get('code') or '')
                if res.get('success'):
                    results.append({
                        'uuid': uuid,
                        'state': 'success',
                        'failure_reason': False,
                    })
                else:
                    state = (
                        BULKSMSBD_CODE_TO_STATE.get(code)
                        or _INTERNAL_CODE_TO_STATE.get(code, 'unknown')
                    )
                    results.append({
                        'uuid': uuid,
                        'state': state,
                        'failure_reason': _('BulkSMS BD error %(code)s: %(detail)s', code=code, detail=res.get('detail') or ''),
                    })
        return results

    def _get_sms_api_error_messages(self):
        """Map provider states to human messages shown on failures."""
        error_dict = super()._get_sms_api_error_messages()
        error_dict.update({
            'sms_credit': _("Your BulkSMS BD account balance is insufficient. Top up at bulksmsbd.net."),
            'sms_acc': _("BulkSMS BD rejected the credentials — check the API key and sender ID in Settings > BD Bulk SMS."),
            'server_error': _("BulkSMS BD could not process the request — check the gateway configuration in Settings > BD Bulk SMS."),
            'sms_number_missing': _("No phone number was given for this SMS."),
            'wrong_number_format': _("The number is not valid for BulkSMS BD (expected 8801XXXXXXXXX)."),
        })
        return error_dict
