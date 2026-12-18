"""Tests for the WebSocket attendance ingestion service (Phase 6D-C).

After the TODAY migration the WebSocket service is a *signal* only: it resolves
PINs and triggers replay, but it no longer writes ``hr.attendance`` directly.
The snapshot/update payloads are non-authoritative and must never produce an
attendance record — attendance now flows exclusively through replay →
``attendance.device.log`` → ``attendance.reconciliation`` → ``hr.attendance``.

These tests cover:

  - PIN→employee resolution (exact barcode, leading-zero strip, unknown).
  - ``snapshot`` / ``update`` / ``event_available`` frames no longer create
    ``hr.attendance`` (replay is the only persistence path; without a
    configured replay API the message is a harmless no-op).
  - Unknown / non-JSON frames are ignored.
"""

from odoo.tests import common


class TestWebsocketService(common.TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env = cls.env(context=dict(cls.env.context, tracking_disable=True))
        cls.service = cls.env["usl.websocket.service"]

        # Hermetic: isolate from pre-existing rows and disable the replay
        # middleware so message handling is a no-op (no network, no writes).
        cls.env["hr.attendance"].sudo().search([]).unlink()
        cls.env["attendance.device.log"].sudo().search([]).unlink()
        ICP = cls.env["ir.config_parameter"].sudo()
        ICP.set_param("usl_websocket.url", "")
        ICP.set_param("usl_websocket.replay_url", "")
        ICP.set_param("usl_websocket.token", "")

        cls.employee = cls.env["hr.employee"].create({
            "name": "Tasmia Binte Monzoor",
            "barcode": "100013",
        })
        cls.employee_zeros = cls.env["hr.employee"].create({
            "name": "Leading Zero",
            "barcode": "4155",
        })

    # ══════════════════════════════════════════════════════════════════════
    # Employee resolution
    # ══════════════════════════════════════════════════════════════════════

    def test_10_resolve_exact_barcode(self):
        emp = self.service._resolve_by_pin("100013")
        self.assertEqual(emp, self.employee)

    def test_11_resolve_leading_zero_strip(self):
        emp = self.service._resolve_by_pin("004155")
        self.assertEqual(emp, self.employee_zeros)

    def test_12_resolve_unknown_pin(self):
        self.assertFalse(self.service._resolve_by_pin("999999"))

    # ══════════════════════════════════════════════════════════════════════
    # Message handling — no direct attendance write
    # ══════════════════════════════════════════════════════════════════════

    def _attendance_count(self):
        return self.env["hr.attendance"].search_count([])

    def _device_log_count(self):
        return self.env["attendance.device.log"].search_count([])

    def test_30_snapshot_message_does_not_write_attendance(self):
        """A snapshot frame is a reconnect signal, not an attendance source.

        It triggers replay catch-up, but the snapshot payload itself must not
        create any ``hr.attendance`` (nor any device.log when the replay API is
        unconfigured).
        """
        import json
        msg = json.dumps({
            "type": "snapshot",
            "snapshot": [
                {
                    "pin": "100013",
                    "name": "Test",
                    "first_entry_bd": "2026-08-13T09:44:25+06:00",
                    "last_entry_bd": "2026-08-13T14:16:40+06:00",
                },
            ],
        })
        self.service._handle_message(msg)
        self.assertEqual(self._attendance_count(), 0)
        self.assertEqual(self._device_log_count(), 0)

    def test_31_update_message_does_not_write_attendance(self):
        """An update frame is informational only — never persisted."""
        import json
        msg = json.dumps({
            "type": "update",
            "trigger": {"pin": "100013", "event_time": "2026-08-13T09:44:25+00:00"},
            "snapshot": [
                {
                    "pin": "100013",
                    "name": "Test",
                    "first_entry_bd": "2026-08-13T09:44:25+06:00",
                    "last_entry_bd": "2026-08-13T14:16:40+06:00",
                },
            ],
        })
        self.service._handle_message(msg)
        self.assertEqual(self._attendance_count(), 0)
        self.assertEqual(self._device_log_count(), 0)

    def test_32_event_available_triggers_replay_not_write(self):
        """An ``event_available`` hint triggers replay (a no-op with no API
        configured) and never fabricates an attendance from the hint."""
        import json
        msg = json.dumps({"type": "event_available", "event_id": 5})
        self.service._handle_message(msg)
        self.assertEqual(self._attendance_count(), 0)
        self.assertEqual(self._device_log_count(), 0)

    def test_33_unknown_message_ignored(self):
        """Frames of unknown type (ping, keepalive) are ignored."""
        import json
        self.service._handle_message(json.dumps({"type": "ping"}))
        self.assertEqual(self._attendance_count(), 0)

    def test_34_non_json_ignored(self):
        self.service._handle_message("this is not json")
        self.assertEqual(self._attendance_count(), 0)
