from collections import defaultdict

from odoo import models


class SmsSms(models.Model):
    _inherit = 'sms.sms'

    def _send(self, unlink_failed=False, unlink_sent=True, raise_exception=False):
        """Keep successfully sent SMS as a visible history.

        Core marks sent SMS ``to_delete=True`` and the autovacuum cron deletes
        them, so Settings > Technical > SMS only ever shows the queue. Forcing
        ``unlink_sent=False`` keeps every sent record in the list as history.
        """
        return super()._send(
            unlink_failed=unlink_failed,
            unlink_sent=False,
            raise_exception=raise_exception,
        )

    def _split_by_api(self):
        """Route queued SMS through the BulkSMS BD gateway when the company
        opted in; leave everything else to the native provider chain."""
        sms_by_company = defaultdict(lambda: self.env['sms.sms'])
        todo_via_super = self.browse()
        for sms in self:
            sms_by_company[sms._get_sms_company()] += sms
        for company, company_sms in sms_by_company.items():
            if company.bd_bulk_sms_active:
                sms_api = company._get_sms_api_class()(self.env)
                sms_api._set_company(company)
                yield sms_api, company_sms
            else:
                todo_via_super += company_sms
        if todo_via_super:
            yield from super()._split_by_api()
