from __future__ import annotations

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    logout_redirect_enabled: bool = fields.Boolean(
        string='Enable Logout Redirect',
        config_parameter='web_logout_redirect.logout_redirect_enabled',
        help='When enabled, users will be redirected to the external URL after logout.',
    )

    logout_redirect_url: str = fields.Char(
        string='Logout Redirect URL',
        config_parameter='web_logout_redirect.logout_redirect_url',
        help='External URL to redirect users after logout. Leave empty to use default Odoo login.',
    )

    seamless_login_url: str = fields.Char(
        string='Corporate Login URL',
        config_parameter='web_logout_redirect.seamless_login_url',
        help='Absolute URL of the corporate website login page to redirect the '
             'browser back to when seamless login fails '
             '(e.g. https://spslbd.com/login).',
    )

    seamless_login_allowed_origins: str = fields.Char(
        string='Seamless Login Allowed Origins',
        config_parameter='web_logout_redirect.seamless_login_allowed_origins',
        help='Comma-separated list of origins permitted to POST credentials to '
             '/api/seamless_login (e.g. https://spslbd.com, http://localhost:3000).',
    )
