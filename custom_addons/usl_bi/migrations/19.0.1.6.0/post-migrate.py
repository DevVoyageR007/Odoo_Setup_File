"""Post-migration for usl_bi 19.0.1.6.0.

Normalizes legacy KPI widget definitions that were previously protected by
noupdate records, ensuring consistent dashboard metrics on upgraded databases.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


WIDGET_UPDATES = {
    "usl_bi.widget_hr_new_hires_mtd": {
        "query_domain": '[("active","=",True),("contract_date_start",">=","__CURRENT_MONTH_START__")]',
        "drill_down_domain": '[("active","=",True),("contract_date_start",">=","__CURRENT_MONTH_START__")]',
    },
    "usl_bi.widget_hr_open_positions": {
        "query_model": "hr.job",
        "query_domain": '[("active","=",True),("no_of_recruitment",">",0)]',
        "drill_down_model": "hr.job",
        "drill_down_domain": '[("active","=",True),("no_of_recruitment",">",0)]',
    },
    "usl_bi.widget_hr_contract_expiring": {
        "query_model": "hr.employee",
        "query_domain": (
            '[("active","=",True),("is_in_contract","=",True),'
            '("contract_date_end",">=","__TODAY__"),'
            '("contract_date_end","<=","__90_DAYS_FROM_TODAY__")]'
        ),
        "drill_down_model": "hr.employee",
        "drill_down_domain": (
            '[("active","=",True),("is_in_contract","=",True),'
            '("contract_date_end",">=","__TODAY__"),'
            '("contract_date_end","<=","__90_DAYS_FROM_TODAY__")]'
        ),
    },
    "usl_bi.widget_dora_deploy_freq": {
        "query_domain": '[("status","=","success"),("sync_finished_at",">=","__30_DAYS_AGO__")]',
        "drill_down_domain": '[("status","=","success"),("sync_finished_at",">=","__30_DAYS_AGO__")]',
    },
    "usl_bi.widget_dora_change_fail": {
        "query_model": "dora.metrics.cache",
        "query_domain": "[]",
        "aggregate_field": "change_failure_rate",
        "aggregate_operation": "avg",
        "drill_down_model": "usl.deployment.audit",
        "drill_down_domain": '[("status","=","failed"),("sync_finished_at",">=","__30_DAYS_AGO__")]',
    },
    "usl_bi.widget_dora_deploy_trend": {
        "query_domain": '[("sync_finished_at",">=","__90_DAYS_AGO__")]',
        "group_by_field": "sync_finished_at:week",
        "drill_down_domain": '[("sync_finished_at",">=","__90_DAYS_AGO__")]',
    },
    "usl_bi.widget_dora_by_status": {
        "query_domain": '[("sync_finished_at",">=","__30_DAYS_AGO__")]',
        "drill_down_model": "usl.deployment.audit",
        "drill_down_domain": '[("sync_finished_at",">=","__30_DAYS_AGO__")]',
    },
    "usl_bi.widget_saas_arr": {
        "title": "ARR (Run Rate)",
        "value_multiplier": 12.0,
    },
    "usl_bi.widget_prog_by_em": {
        "title": "Programmes by Director",
        "group_by_field": "director_id",
    },
}


def _write_xmlid(env, xmlid, vals):
    rec = env.ref(xmlid, raise_if_not_found=False)
    if not rec:
        return False
    safe_vals = {k: v for k, v in vals.items() if k in rec._fields}
    if not safe_vals:
        return False
    rec.sudo().write(safe_vals)
    _logger.info("usl_bi 19.0.1.6.0: updated %s", xmlid)
    return True


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})

    for xmlid, vals in WIDGET_UPDATES.items():
        _write_xmlid(env, xmlid, vals)

    # If CSM portfolio dashboard exists, keep it as the single active
    # customer_success dashboard and archive the legacy BI dashboard.
    legacy = env.ref("usl_bi.dashboard_customer_success", raise_if_not_found=False)
    csm = env.ref("usl_csm.dashboard_csm_portfolio", raise_if_not_found=False)
    if legacy and csm and legacy.active and csm.active:
        legacy.sudo().write({"active": False})
        _logger.info("usl_bi 19.0.1.6.0: archived legacy customer_success dashboard")
