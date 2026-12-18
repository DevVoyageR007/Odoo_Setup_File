# migrations/19.0.1.1.0/pre-migration.py
"""Phase 5B — re-home attendance-domain records from ``usl_hr_payroll`` to
``usl_attendances``.

Moves the ``ir_model_data`` external IDs for ``attendance.device.log``,
``attendance.sync.service``, ``usl.attendance.finalization.*`` and the ZKTeco
config/import models — plus their views, actions, menus, ACLs and crons — from
``usl_hr_payroll`` to ``usl_attendances``.

The physical ``attendance_device_log`` table, its rows, the ``event_id`` column
and the partial unique index are NOT touched.  ``UPDATE`` (not ``DELETE``) is
used so every referenced record keeps its ``res_id`` and nothing cascades; the
migration is therefore idempotent and re-runnable.
"""

import logging

_logger = logging.getLogger(__name__)


def migrate(cr, version):
    _logger.info("PRE-MIGRATE usl_attendances 19.0.1.1.0: re-homing attendance XML IDs")

    # 1. Models (auto-generated ``model_*`` external IDs).
    cr.execute("""
        UPDATE ir_model_data SET module = 'usl_attendances'
        WHERE module = 'usl_hr_payroll' AND model = 'ir.model'
          AND name IN (
              'model_attendance_device_log',
              'model_attendance_sync_service',
              'model_usl_attendance_finalization_state',
              'model_usl_attendance_finalization_service',
              'model_usl_zkteco_config',
              'model_usl_zkteco_attendance_import'
          )
    """)

    # 2. Fields (auto-generated ``field_*`` external IDs).
    cr.execute("""
        UPDATE ir_model_data SET module = 'usl_attendances'
        WHERE module = 'usl_hr_payroll' AND model = 'ir.model.fields'
          AND (
              name LIKE 'field_attendance_device_log%'
              OR name LIKE 'field_attendance_sync_service%'
              OR name LIKE 'field_usl_attendance_finalization_state%'
              OR name LIKE 'field_usl_attendance_finalization_service%'
              OR name LIKE 'field_usl_zkteco_config%'
              OR name LIKE 'field_usl_zkteco_attendance_import%'
          )
    """)

    # 3. Selections (auto-generated ``selection__*`` external IDs).
    cr.execute("""
        UPDATE ir_model_data SET module = 'usl_attendances'
        WHERE module = 'usl_hr_payroll' AND model = 'ir.model.fields.selection'
          AND (
              name LIKE 'selection__attendance_device_log%'
              OR name LIKE 'selection__attendance_sync_service%'
              OR name LIKE 'selection__usl_attendance_finalization_state%'
              OR name LIKE 'selection__usl_attendance_finalization_service%'
              OR name LIKE 'selection__usl_zkteco_config%'
              OR name LIKE 'selection__usl_zkteco_attendance_import%'
          )
    """)

    # 4. Views / actions / menus / ACLs / crons (XML + CSV defined).
    cr.execute("""
        UPDATE ir_model_data SET module = 'usl_attendances'
        WHERE module = 'usl_hr_payroll'
          AND name IN (
              'view_attendance_device_log_tree',
              'view_attendance_device_log_form',
              'view_attendance_device_log_search',
              'view_attendance_device_log_middleware_list',
              'view_attendance_device_log_middleware_search',
              'view_zkteco_config_tree',
              'view_zkteco_config_form',
              'view_zkteco_attendance_import_form',
              'action_attendance_device_log',
              'action_middleware_device_logs',
              'action_zkteco_config',
              'action_zkteco_attendance_import',
              'menu_attendance_device_log',
              'menu_middleware_device_logs',
              'cron_attendance_import',
              'cron_attendance_import_ir_actions_server',
              'cron_attendance_finalization',
              'cron_attendance_finalization_ir_actions_server',
              'access_attendance_device_log_mgr',
              'access_attendance_device_log_user',
              'access_usl_attendance_finalization_state_mgr',
              'access_usl_attendance_finalization_state_officer',
              'access_usl_attendance_finalization_state_system'
          )
    """)

    _logger.info("PRE-MIGRATE usl_attendances 19.0.1.1.0: re-homing complete")
