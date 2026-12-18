"""Settings for the WebSocket attendance ingestion client.

Adds a "WebSocket Integration" section to Settings → Attendances with the
connection URL and shared token, backed by ``ir.config_parameter`` keys
(``usl_websocket.*``).  The token is written back to the parameter only when
the user saves; the status fields are read-only telemetry from the running
client.
"""

from odoo import api, fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    # ── Configurable fields ──────────────────────────────────────────────

    usl_websocket_enabled = fields.Boolean(
        string="Enable WebSocket Ingestion",
        help="Ingest live attendance from the ZKTeco publisher WebSocket "
             "into hr.attendance.",
    )
    usl_websocket_url = fields.Char(
        string="WebSocket URL",
        help="WebSocket endpoint, e.g. ws://127.0.0.1:8000/ws",
    )
    usl_websocket_token = fields.Char(
        string="Authentication Token",
        help="Shared secret passed as ?token=... (the publisher's "
             "WS_AUTH_TOKEN).",
    )

    # ── Read-only status (telemetry from the running client) ─────────────

    usl_websocket_status = fields.Char(string="Connection Status", readonly=True)
    usl_websocket_last_connected_at = fields.Char(
        string="Last Connected", readonly=True,
    )
    usl_websocket_last_message_at = fields.Char(
        string="Last Message", readonly=True,
    )
    usl_websocket_last_error = fields.Text(string="Last Error", readonly=True)

    # ── Parameter <-> settings bridge ────────────────────────────────────

    @api.model
    def get_values(self):
        res = super().get_values()
        ICP = self.env["ir.config_parameter"].sudo()
        res.update(
            usl_websocket_enabled=ICP.get_param(
                "usl_websocket.enabled", "False"
            ).lower() in ("true", "1", "yes"),
            usl_websocket_url=ICP.get_param("usl_websocket.url", ""),
            usl_websocket_token=ICP.get_param("usl_websocket.token", ""),
            usl_websocket_status=ICP.get_param(
                "usl_websocket.status", "never_started",
            ),
            usl_websocket_last_connected_at=ICP.get_param(
                "usl_websocket.last_connected_at", "",
            ),
            usl_websocket_last_message_at=ICP.get_param(
                "usl_websocket.last_message_at", "",
            ),
            usl_websocket_last_error=ICP.get_param(
                "usl_websocket.last_error", "",
            ),
        )
        return res

    def set_values(self):
        super().set_values()
        ICP = self.env["ir.config_parameter"].sudo()
        ICP.set_param(
            "usl_websocket.enabled",
            "True" if self.usl_websocket_enabled else "False",
        )
        ICP.set_param(
            "usl_websocket.url", (self.usl_websocket_url or "").strip(),
        )
        ICP.set_param(
            "usl_websocket.token", (self.usl_websocket_token or "").strip(),
        )

    # ── Buttons ──────────────────────────────────────────────────────────

    def action_start_websocket(self):
        """Persist current values, then start/restart the client."""
        self.set_values()
        result = self.env["usl.websocket.service"].start()
        return self._websocket_notification(result)

    def action_stop_websocket(self):
        result = self.env["usl.websocket.service"].stop()
        return self._websocket_notification(result)

    @api.model
    def _websocket_notification(self, result: dict):
        ok = result.get("status") not in ("error",)
        return {
            "type": "ir.actions.client",
            "tag": "display_notification",
            "params": {
                "title": "WebSocket Client",
                "message": result.get("message", ""),
                "type": "success" if ok else "danger",
                "sticky": False,
            },
        }
