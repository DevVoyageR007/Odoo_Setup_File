# migrations/19.0.1.1.1/post-migration.py
"""Phase 5C — remove the legacy REST middleware (``usl.middleware.*``).

Retires the three old REST-pull models and their supporting records:

* ``usl.middleware.sync.state``   (concrete — owns the ``usl_middleware_sync_state`` table)
* ``usl.middleware.sync.service`` (abstract)
* ``usl.middleware.http.client``  (abstract)

Also removes the middleware-only cron + action-server + "Event Logs" UI, the
``usl_middleware.*`` config parameters, and the ``usl_middleware_sync_state``
table (10 rows of sync-cursor bookkeeping).

The ``attendance.device.log`` model, its ``attendance_device_log`` table, the
``event_id`` column, the partial unique index, and the ``middleware_api`` source
selection are deliberately left intact.
"""

import logging

_logger = logging.getLogger(__name__)

# Concrete model whose physical table must be dropped (the two abstract models
# have no table of their own).
_RETIRED_MODELS = (
    "usl.middleware.sync.state",
    "usl.middleware.sync.service",
    "usl.middleware.http.client",
)
_RETIRED_IN = "(%s)" % ", ".join("'%s'" % m for m in _RETIRED_MODELS)


def migrate(cr, version):
    _logger.info("POST-MIGRATE usl_attendances 19.0.1.1.1: removing legacy REST middleware")

    # 1. Middleware cron + action-server + "Event Logs" UI.  The ir.cron row
    #    references its ir.act_server with ON DELETE RESTRICT, so delete the
    #    cron before its action server.  (res_ids are resolved from ir_model_data
    #    while those external IDs are still present.)
    cr.execute("""
        DELETE FROM ir_cron
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.cron' AND name = 'cron_middleware_sync')
    """)
    cr.execute("""
        DELETE FROM ir_act_server
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.actions.server'
                      AND name = 'cron_middleware_sync_ir_actions_server')
    """)
    cr.execute("""
        DELETE FROM ir_ui_menu
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.ui.menu' AND name = 'menu_middleware_device_logs')
    """)
    cr.execute("""
        DELETE FROM ir_act_window
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.actions.act_window'
                      AND name = 'action_middleware_device_logs')
    """)
    cr.execute("""
        DELETE FROM ir_ui_view
        WHERE id IN (SELECT res_id FROM ir_model_data
                     WHERE model = 'ir.ui.view'
                       AND name IN ('view_attendance_device_log_middleware_list',
                                    'view_attendance_device_log_middleware_search'))
    """)

    # 2. External-ID registry entries for the retired models + their fields,
    #    selections and ACLs, plus the cron/UI records deleted above.
    cr.execute("""
        DELETE FROM ir_model_data
        WHERE name IN (
            'model_usl_middleware_sync_state',
            'model_usl_middleware_sync_service',
            'model_usl_middleware_http_client',
            'access_usl_middleware_sync_state_mgr',
            'access_usl_middleware_sync_state_officer',
            'access_usl_middleware_sync_state_system',
            'cron_middleware_sync',
            'cron_middleware_sync_ir_actions_server',
            'action_middleware_device_logs',
            'menu_middleware_device_logs',
            'view_attendance_device_log_middleware_list',
            'view_attendance_device_log_middleware_search'
        )
        OR name LIKE 'field_usl_middleware_%'
        OR name LIKE 'selection__usl_middleware_%'
    """)

    # 3. Model metadata, children first so FK constraints never trip.
    cr.execute("""
        DELETE FROM ir_model_access
        WHERE model_id IN (SELECT id FROM ir_model WHERE model IN %s)
    """ % _RETIRED_IN)
    cr.execute("""
        DELETE FROM ir_model_fields_selection
        WHERE field_id IN (
            SELECT id FROM ir_model_fields
            WHERE model_id IN (SELECT id FROM ir_model WHERE model IN %s)
        )
    """ % _RETIRED_IN)
    cr.execute("""
        DELETE FROM ir_model_fields
        WHERE model_id IN (SELECT id FROM ir_model WHERE model IN %s)
    """ % _RETIRED_IN)
    cr.execute("""
        DELETE FROM ir_model_constraint
        WHERE model IN (SELECT id FROM ir_model WHERE model IN %s)
    """ % _RETIRED_IN)
    cr.execute("""
        DELETE FROM ir_model
        WHERE model IN %s
    """ % _RETIRED_IN)

    # 4. Drop the sync-state table (10 rows of cursor bookkeeping).
    cr.execute("DROP TABLE IF EXISTS usl_middleware_sync_state")

    # 5. Obsolete middleware config parameters (auto-sync toggle was the only
    #    one actually stored; the rest never persisted).
    cr.execute("DELETE FROM ir_config_parameter WHERE key LIKE 'usl_middleware.%'")

    _logger.info("POST-MIGRATE usl_attendances 19.0.1.1.1: legacy REST middleware removed")
