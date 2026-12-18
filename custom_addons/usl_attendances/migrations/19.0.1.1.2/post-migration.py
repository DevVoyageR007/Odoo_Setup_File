# migrations/19.0.1.1.2/post-migration.py
"""Phase 6C/D — retire the manual ZKTeco CSV import
(``usl.zkteco.attendance.import``).

Removes the manual "Import Attendance" wizard and its 15-minute cron — the last
competing writer that created ``hr.attendance`` directly (bypassing
``attendance.device.log`` → ``attendance.reconciliation``).

Attendance now flows exclusively through the middleware replay →
``attendance.device.log`` → ``attendance.reconciliation`` → ``hr.attendance``
chain, so the manual CSV importer (``device import → hr.attendance``) is
retired.

``usl.zkteco.config`` (device configuration, read by the dashboard) is kept.
"""

import logging

_logger = logging.getLogger(__name__)

# Concrete TransientModel whose physical table must be dropped.
_RETIRED_MODEL = "usl.zkteco.attendance.import"


def migrate(cr, version):
    _logger.info("POST-MIGRATE usl_attendances 19.0.1.1.2: removing manual CSV import")

    # 1. Cron + server action.  The cron references its ir_act_server with
    #    ON DELETE RESTRICT, so delete the cron first; the server action
    #    references the retired model, so delete it before the model below.
    cr.execute("""
        DELETE FROM ir_cron
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.cron' AND name = 'cron_attendance_import')
    """)
    cr.execute("""
        DELETE FROM ir_act_server
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.actions.server'
                      AND name = 'cron_attendance_import_ir_actions_server')
    """)

    # 2. Import wizard action + view.
    cr.execute("""
        DELETE FROM ir_act_window
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.actions.act_window'
                      AND name = 'action_zkteco_attendance_import')
    """)
    cr.execute("""
        DELETE FROM ir_ui_view
        WHERE id = (SELECT res_id FROM ir_model_data
                    WHERE model = 'ir.ui.view'
                      AND name = 'view_zkteco_attendance_import_form')
    """)

    # 3. External-ID registry entries for the retired model + its fields,
    #    selections, ACLs, cron/action/view.
    cr.execute("""
        DELETE FROM ir_model_data
        WHERE name IN (
            'model_usl_zkteco_attendance_import',
            'access_usl_zkteco_attendance_import_hr',
            'access_usl_zkteco_attendance_import_system',
            'cron_attendance_import',
            'cron_attendance_import_ir_actions_server',
            'action_zkteco_attendance_import',
            'view_zkteco_attendance_import_form'
        )
        OR name LIKE 'field_usl_zkteco_attendance_import__%'
        OR name LIKE 'selection__usl_zkteco_attendance_import__%'
    """)

    # 4. Model metadata, children first so FK constraints never trip.
    cr.execute("""
        DELETE FROM ir_model_access
        WHERE model_id = (SELECT id FROM ir_model WHERE model = %s)
    """, (_RETIRED_MODEL,))
    cr.execute("""
        DELETE FROM ir_model_fields_selection
        WHERE field_id IN (
            SELECT id FROM ir_model_fields
            WHERE model_id = (SELECT id FROM ir_model WHERE model = %s)
        )
    """, (_RETIRED_MODEL,))
    cr.execute("""
        DELETE FROM ir_model_fields
        WHERE model_id = (SELECT id FROM ir_model WHERE model = %s)
    """, (_RETIRED_MODEL,))
    cr.execute("""
        DELETE FROM ir_model_constraint
        WHERE model = (SELECT id FROM ir_model WHERE model = %s)
    """, (_RETIRED_MODEL,))
    cr.execute("""
        DELETE FROM ir_model
        WHERE model = %s
    """, (_RETIRED_MODEL,))

    # 5. Drop the transient table.
    cr.execute("DROP TABLE IF EXISTS usl_zkteco_attendance_import")

    _logger.info("POST-MIGRATE usl_attendances 19.0.1.1.2: manual CSV import removed")
