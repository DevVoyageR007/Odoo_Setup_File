from odoo import api, fields, models


class BdBulkSmsBalanceWizard(models.TransientModel):
    """Read-only view of the BulkSMS BD account balance (getBalanceApi)."""

    _name = "bd.bulk.sms.balance.wizard"
    _description = "BulkSMS BD Account Balance"

    balance = fields.Char(string="Balance (BDT)", readonly=True)
    detail = fields.Char(string="Status", readonly=True)
    fetched_at = fields.Datetime(string="Fetched At", readonly=True)

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        res.update(self._fetch_balance_values())
        return res

    def _fetch_balance_values(self):
        """Probe the free getBalanceApi endpoint (costs no SMS credit)."""
        result = self.env["bd.bulk.sms.gateway"].sudo().test_connection()
        return {
            "balance": result["balance"] or "",
            "detail": "Connected" if result["success"] else result["detail"],
            "fetched_at": fields.Datetime.now(),
        }

    def action_refresh(self):
        self.ensure_one()
        self.write(self._fetch_balance_values())
        return True
