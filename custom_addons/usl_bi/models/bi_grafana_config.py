# usl_bi/models/bi_grafana_config.py

import logging
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)


class BIGrafanaConfig(models.Model):
    _name = "usl.bi.grafana.config"
    _description = "Grafana Embed Configuration"
    _check_company_auto = True

    name = fields.Char(string="Name", required=True, default="Grafana Configuration")
    base_url = fields.Char(
        string="Grafana Base URL", required=True,
        help="e.g., https://grafana.unisoft.local",
    )
    embed_url = fields.Char(
        string="Dashboard Embed URL",
        help="Full iframe embed URL for the Grafana dashboard.",
    )
    keycloak_client_id = fields.Char(
        string="Keycloak Client ID",
        help="Keycloak OIDC client ID for SSO authentication to Grafana.",
    )
    keycloak_realm = fields.Char(string="Keycloak Realm")
    is_sso_enabled = fields.Boolean(string="SSO Enabled", default=True)
    refresh_interval = fields.Integer(
        string="Auto-Refresh (seconds)", default=300,
        help="iframe auto-refresh interval. 300s = 5 minutes per Prometheus pull cadence.",
    )
    active = fields.Boolean(default=True)
    company_id = fields.Many2one(
        "res.company", default=lambda self: self.env.company,
        required=True, index=True,
    )

    _sql_constraints = [
        ("unique_grafana_config_per_company",
         "UNIQUE(company_id)",
         "Only one Grafana configuration per company is allowed."),
    ]

    @api.constrains("base_url")
    def _check_base_url(self):
        for rec in self:
            if rec.base_url and not rec.base_url.startswith(("http://", "https://")):
                raise ValidationError(
                    _("Base URL must start with http:// or https://")
                )

    def get_iframe_html(self):
        """Return the HTML iframe snippet for embedding Grafana."""
        self.ensure_one()
        if not self.embed_url:
            return ""
        refresh = self.refresh_interval
        return (
            f'<iframe src="{self.embed_url}" '
            f'width="100%" height="600" frameborder="0" '
            f'data-refresh-interval="{refresh}"></iframe>'
        )
