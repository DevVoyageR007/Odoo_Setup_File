import re

from odoo import _, fields, models
from odoo.addons.bd_bulk_sms.models.bd_bulk_sms_gateway import _normalize_number
from odoo.exceptions import UserError


class BdBulkSmsSendWizard(models.TransientModel):
    """Send one SMS to many recipients at once (contacts and/or raw numbers)."""

    _name = "bd.bulk.sms.send.wizard"
    _description = "Send Bulk SMS"

    partner_ids = fields.Many2many(
        "res.partner",
        string="Contacts",
        help="Pick as many contacts as you need — each one with a mobile/phone"
             " number receives the message.",
    )
    numbers = fields.Text(
        string="Numbers",
        help="Extra phone numbers, separated by commas or new lines"
             " (e.g. 8801XXXXXXXXX, 8801YYYYYYYYY). Any format is accepted:"
             " +880..., 880... or 01... — duplicates are collapsed.",
    )
    body = fields.Text(string="Message", required=True)

    @staticmethod
    def _partner_number(partner):
        """Best phone number of a partner (mobile when the module providing
        that field is installed, else phone)."""
        return ((getattr(partner, "mobile", False) or partner.phone) or "").strip()

    def _collect_recipients(self):
        """Merge contacts' numbers and free-typed numbers into one map.

        Numbers are normalised (8801XXXXXXXXX) before deduplication so the
        same person typed in different formats is only sent one SMS.

        :return: dict {number: partner_id or False}, duplicates collapsed
        """
        self.ensure_one()
        recipients = {}
        for partner in self.partner_ids:
            number = _normalize_number(self._partner_number(partner))
            if number and len(number) >= 10:
                recipients.setdefault(number, partner.id)
        for part in re.split(r"[,\n;]+", self.numbers or ""):
            number = _normalize_number(part)
            if number and len(number) >= 10:
                recipients.setdefault(number, False)
        return recipients

    def action_send(self):
        self.ensure_one()
        if not self.body.strip():
            raise UserError(_("Write a message before sending."))

        recipients = self._collect_recipients()
        if not recipients:
            raise UserError(_("Pick at least one contact or type at least one number."))

        partners_without_number = self.partner_ids.filtered(
            lambda p: not self._partner_number(p)
        )

        sms_records = self.env["sms.sms"].create([
            {"number": number, "body": self.body, "partner_id": partner_id}
            for number, partner_id in recipients.items()
        ])
        # Native queue path: routes through BulkSMS BD and keeps history
        sms_records.send()

        message = _(
            "%(sent)d SMS queued for sending (%(total)d recipients).",
            sent=len(sms_records), total=len(recipients),
        )
        if partners_without_number:
            message += " " + _(
                "%(skipped)d contact(s) skipped (no phone number).",
                skipped=len(partners_without_number),
            )
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": _("Bulk SMS"),
                "message": message,
                "type": "success",
                "sticky": False,
            },
        }
