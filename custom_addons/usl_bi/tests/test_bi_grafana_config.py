# tests/test_bi_grafana_config.py
# Grafana embed configuration — creation, validation, iframe HTML, constraints

from odoo.tests import common, tagged
from odoo.exceptions import ValidationError


@tagged("post_install", "-at_install", "usl_bi")
class TestBIGrafanaConfig(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.GrafanaConfig = cls.env["usl.bi.grafana.config"]

    # ── Creation ─────────────────────────────────────────

    def test_01_create_grafana_config(self):
        """Grafana config can be created with valid data."""
        config = self.GrafanaConfig.create({
            "name": "Grafana Prod",
            "base_url": "https://grafana.unisoft.local",
            "embed_url": "https://grafana.unisoft.local/d-solo/abc123",
            "keycloak_client_id": "odoo-bi",
            "keycloak_realm": "unisoft",
            "is_sso_enabled": True,
            "refresh_interval": 300,
        })
        self.assertTrue(config.exists())
        self.assertEqual(config.name, "Grafana Prod")
        self.assertTrue(config.is_sso_enabled)
        self.assertEqual(config.refresh_interval, 300)

    def test_02_default_values(self):
        """Grafana config has sensible defaults."""
        config = self.GrafanaConfig.create({
            "name": "Default Config",
            "base_url": "https://grafana.unisoft.local",
        })
        self.assertTrue(config.active)
        self.assertTrue(config.is_sso_enabled)
        self.assertEqual(config.refresh_interval, 300)

    # ── Base URL Validation ──────────────────────────────

    def test_03_base_url_must_start_with_http(self):
        """Base URL must start with http:// or https://."""
        with self.assertRaises(ValidationError):
            self.GrafanaConfig.create({
                "name": "Bad URL Config",
                "base_url": "ftp://grafana.unisoft.local",
            })

    def test_04_base_url_accepts_https(self):
        """Base URL starting with https:// is valid."""
        config = self.GrafanaConfig.create({
            "name": "HTTPS Config",
            "base_url": "https://grafana.unisoft.local",
        })
        self.assertEqual(config.base_url, "https://grafana.unisoft.local")

    def test_05_base_url_accepts_http(self):
        """Base URL starting with http:// is valid."""
        config = self.GrafanaConfig.create({
            "name": "HTTP Config",
            "base_url": "http://grafana.unisoft.local",
        })
        self.assertEqual(config.base_url, "http://grafana.unisoft.local")

    def test_06_base_url_constraint_on_write(self):
        """URL validation fires on write too."""
        config = self.GrafanaConfig.create({
            "name": "Write Test Config",
            "base_url": "https://grafana.unisoft.local",
        })
        with self.assertRaises(ValidationError):
            config.write({"base_url": "invalid-url"})

    # ── Uniqueness Constraint ────────────────────────────

    def test_07_unique_per_company(self):
        """Only one Grafana config per company is allowed."""
        self.GrafanaConfig.create({
            "name": "First Config",
            "base_url": "https://grafana1.unisoft.local",
        })
        with self.assertRaises(ValidationError):
            self.GrafanaConfig.create({
                "name": "Second Config",
                "base_url": "https://grafana2.unisoft.local",
            })

    # ── Iframe HTML Generation ───────────────────────────

    def test_08_get_iframe_html_with_embed_url(self):
        """Iframe HTML is generated when embed_url is set."""
        config = self.GrafanaConfig.create({
            "name": "Iframe Config",
            "base_url": "https://grafana.unisoft.local",
            "embed_url": "https://grafana.unisoft.local/d-solo/abc123",
            "refresh_interval": 60,
        })
        html = config.get_iframe_html()
        self.assertIn("iframe", html)
        self.assertIn("https://grafana.unisoft.local/d-solo/abc123", html)
        self.assertIn('data-refresh-interval="60"', html)

    def test_09_get_iframe_html_without_embed_url(self):
        """Iframe HTML returns empty string when no embed_url."""
        config = self.GrafanaConfig.create({
            "name": "No Embed Config",
            "base_url": "https://grafana.unisoft.local",
        })
        html = config.get_iframe_html()
        self.assertEqual(html, "")

    def test_10_ssc_disabled_config(self):
        """Config with SSO disabled still creates fine."""
        config = self.GrafanaConfig.create({
            "name": "SSO Off",
            "base_url": "https://grafana.unisoft.local",
            "is_sso_enabled": False,
        })
        self.assertFalse(config.is_sso_enabled)
