"""Redis Pub/Sub service for real-time attendance notifications.

This is a lightweight notification layer.  Redis is used **only** to notify
dashboards that new data is available — the database remains the single
source of truth for all attendance data.

Redis connection is configured via system parameters:
    ``attendance.redis.host`` — Redis host (default: ``localhost``)
    ``attendance.redis.port`` — Redis port (default: ``6379``)
    ``attendance.redis.db``   — Redis DB number (default: ``0``)
    ``attendance.redis.password`` — Redis password (default: none)

If Redis is unreachable, all methods fail silently — attendance operations
must never be blocked by a Redis outage.
"""

import json as _json
import logging

from odoo import models

_logger = logging.getLogger(__name__)

# ── Redis keys / channel constants ────────────────────────────────────────

REDIS_CHANNEL = "attendance:updates"
REDIS_LAST_UPDATE_KEY = "attendance:last_update"


class AttendanceRedisService(models.AbstractModel):
    _name = "attendance.redis.service"
    _description = "Attendance Redis Pub/Sub Service"

    # ── Public API ────────────────────────────────────────────────────────

    def publish_update(self, employee_id, event="attendance_updated"):
        """Publish a lightweight event after attendance is saved to the DB.

        This is called **after** the database transaction has succeeded.
        If Redis is unavailable the failure is logged and swallowed — it
        must never prevent attendance from being recorded.

        :param int employee_id:  The employee whose attendance changed.
        :param str event:        Event type label.
        """
        client = self._connect()
        if client is None:
            return

        from datetime import datetime

        timestamp = datetime.utcnow().isoformat()
        payload = _json.dumps(
            {
                "employee_id": employee_id,
                "timestamp": timestamp,
                "event": event,
            },
            default=str,
        )

        try:
            client.publish(REDIS_CHANNEL, payload)
            client.set(REDIS_LAST_UPDATE_KEY, timestamp)
            _logger.debug("Redis: published %s", payload)
        except Exception as exc:
            _logger.warning("Redis publish failed (non-fatal): %s", exc)
        finally:
            self._disconnect(client)

    def get_last_update_timestamp(self):
        """Return the ISO timestamp of the most recent attendance update,
        or ``None`` if Redis is unavailable or the key has never been set.
        """
        client = self._connect()
        if client is None:
            return None
        try:
            val = client.get(REDIS_LAST_UPDATE_KEY)
            return val.decode("utf-8") if val else None
        except Exception as exc:
            _logger.warning("Redis read failed (non-fatal): %s", exc)
            return None
        finally:
            self._disconnect(client)

    # ── Connection helpers ─────────────────────────────────────────────────

    def _connect(self):
        """Create and return a Redis client, or ``None`` on failure."""
        try:
            import redis
        except ImportError:
            _logger.warning(
                "redis Python package not installed — real-time updates disabled"
            )
            return None

        conf = self.env["ir.config_parameter"].sudo()
        host = conf.get_param("attendance.redis.host", "localhost")
        port = conf.get_param("attendance.redis.port", "6379")
        db = conf.get_param("attendance.redis.db", "0")
        password = conf.get_param("attendance.redis.password", "")

        try:
            client = redis.Redis(
                host=host,
                port=int(port),
                db=int(db),
                password=password or None,
                socket_connect_timeout=2,
                socket_timeout=2,
                decode_responses=False,
            )
            client.ping()  # fail fast if Redis is unreachable
            return client
        except Exception as exc:
            _logger.info(
                "Redis not available at %s:%s — %s. Real-time updates disabled.",
                host, port, exc,
            )
            return None

    def _disconnect(self, client):
        """Safely close the Redis connection."""
        if client is None:
            return
        try:
            client.close()
        except Exception:
            pass
