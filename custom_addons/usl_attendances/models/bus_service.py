"""Odoo-native bus service for real-time attendance notifications.

This service bridges attendance changes to connected browsers using Odoo 19's
built-in ``bus.bus`` infrastructure (PostgreSQL NOTIFY → WebSocket → browser).

It is completely independent from the Redis notification service
(``attendance.redis.service``).  Both are called by ``hr.attendance`` hooks,
and each fails independently — neither can block attendance processing.

Architecture::

    hr.attendance (create / write)
        │
        ├── PostgreSQL (source of truth)
        ├── attendance.redis.service.publish_update()   ← optional, external consumers
        └── attendance.bus.service.publish_event()      ← browser dashboards
                │
                ▼
        bus.bus._sendone("attendance", "attendance_changed", {...})
                │
                ▼
        PostgreSQL NOTIFY imbus → WebSocket → browser
"""

import logging

from odoo import models

_logger = logging.getLogger(__name__)

# Channel and notification-type constants — kept as module-level strings so
# the JS side can match them exactly.
BUS_CHANNEL = "attendance"
NOTIFY_TYPE = "attendance_changed"


class AttendanceBusService(models.AbstractModel):
    _name = "attendance.bus.service"
    _description = "Attendance Odoo Bus Notification Service"

    # ── Public API ────────────────────────────────────────────────────────

    def publish_event(self, attendance_id, employee_id, company_id,
                      changed_fields=None, event_type="attendance_changed"):
        """Send a lightweight event to all dashboards via the Odoo bus.

        Called **after** the database transaction has committed.  The event
        contains only metadata — the dashboard fetches actual data from the
        database after receiving the notification.

        :param int attendance_id:   ID of the ``hr.attendance`` record.
        :param int employee_id:     Employee whose attendance changed.
        :param int company_id:      Company the employee belongs to.
        :param list changed_fields: Which fields changed (e.g. ``["check_in"]``).
        :param str event_type:      Event label.
        """
        try:
            from datetime import datetime

            timestamp = datetime.utcnow().isoformat()
            message = {
                "attendance_id": attendance_id,
                "employee_id": employee_id,
                "company_id": company_id,
                "changed_fields": changed_fields or [],
                "event_type": event_type,
                "timestamp": timestamp,
            }
            self.env["bus.bus"]._sendone(BUS_CHANNEL, NOTIFY_TYPE, message)
            _logger.debug("Bus: sent attendance_changed for employee %s", employee_id)
        except Exception as exc:
            _logger.warning(
                "Odoo bus notification failed (non-fatal): %s", exc
            )
