# usl_attendances/models/zkteco_config.py
"""ZKTeco biometric device configuration."""

import logging
from odoo import fields, models, _

_logger = logging.getLogger(__name__)


class ZktecoConfig(models.Model):
    _name = "usl.zkteco.config"
    _description = "ZKTeco Device Configuration"
    _check_company_auto = True
    _order = "name"

    name = fields.Char(string="Device Name", required=True)
    device_ip = fields.Char(string="Device IP Address", required=True)
    port = fields.Integer(string="Port", default=4370)
    protocol = fields.Selection([
        ("csv", "CSV File Export"), ("tcp", "TCP/IP Push SDK"),
    ], string="Protocol", default="csv", required=True)
    timezone = fields.Selection([("+06", "BDT (+06:00)")], default="+06", required=True)
    active = fields.Boolean(default=True)
    company_id = fields.Many2one("res.company",
        default=lambda self: self.env.company, required=True)

    def action_test_connection(self):
        self.ensure_one()
        import socket
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            result = sock.connect_ex((self.device_ip, self.port))
            sock.close()
            if result == 0:
                _logger.info("ZKTeco device %s reachable at %s:%s", self.name, self.device_ip, self.port)
                return {"type": "ir.actions.client", "tag": "display_notification",
                        "params": {"title": _("Connected"), "message": _("ZKTeco device reachable."), "type": "success"}}
            else:
                return {"type": "ir.actions.client", "tag": "display_notification",
                        "params": {"title": _("Unreachable"), "message": _("Connection failed (code %d).", result), "type": "danger"}}
        except Exception as e:
            _logger.error("ZKTeco test failed: %s", e)
            return {"type": "ir.actions.client", "tag": "display_notification",
                    "params": {"title": _("Error"), "message": str(e), "type": "danger"}}
