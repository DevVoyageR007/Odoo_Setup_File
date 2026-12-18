"""Timezone default for new users and partners.

No jurisdiction-specific default is imposed.  The timezone defaults
to the value returned by :meth:`_default_timezone`, which prefers the
current user's timezone and falls back to ``None`` (UTC).  Each
company should configure its timezone explicitly.
"""

from odoo import api, models


class ResUsers(models.Model):
    _inherit = "res.users"

    @api.model
    def _default_timezone(self):
        """Return a sensible default timezone for new users."""
        return self.env.user.tz or None

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("tz"):
                tz = self._default_timezone()
                if tz:
                    vals["tz"] = tz
        return super().create(vals_list)


class ResPartner(models.Model):
    _inherit = "res.partner"

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("tz"):
                tz = self.env.user.tz if self.env else None
                if tz:
                    vals["tz"] = tz
        return super().create(vals_list)
