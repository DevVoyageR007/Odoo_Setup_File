"""19.0.1.7.8 — fill the Employee Dashboard's three-KPI row.

With the Attendance tile removed (19.0.1.7.7) the Employee Dashboard's
first row held three quarter-width KPIs, leaving one blank grid column
on the right.  The three KPIs ("My Open Tasks", "Overdue Tasks",
"Pending Leave Requests") move to the new third width (33), so
3 × 1/3 fills the row with no gap.

Records are matched by the module's own XML IDs first, falling back to
dashboard_type + title so databases where the xmlid was lost (e.g.
re-created shared dashboards after 19.0.1.7.5) are updated as well.
Only records still at width 25 are touched — a width an administrator
chose deliberately is never overwritten.

Idempotent: safe to run repeatedly.
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

WIDGET_XMLIDS = [
    "usl_bi.widget_emp_my_tasks",
    "usl_bi.widget_emp_overdue_tasks",
    "usl_bi.widget_emp_leave_requests",
]

WIDGET_TITLES = [
    "My Open Tasks",
    "Overdue Tasks",
    "Pending Leave Requests",
]


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    Widget = env["usl.bi.dashboard.widget"].sudo().with_context(active_test=False)

    widgets = Widget.browse()
    for xmlid in WIDGET_XMLIDS:
        rec = env.ref(xmlid, raise_if_not_found=False)
        if rec and rec.exists():
            widgets |= rec
    widgets |= Widget.search([
        ("title", "in", WIDGET_TITLES),
        ("dashboard_id.dashboard_type", "=", "employee"),
    ])

    # Never override a width an administrator deliberately changed.
    to_widen = widgets.filtered(lambda w: w.width == "25")
    if to_widen:
        to_widen.write({"width": "33"})
        _logger.info(
            "19.0.1.7.8: widened Employee Dashboard KPIs to 1/3 width: %s",
            to_widen.mapped("title"),
        )

    env.registry.clear_cache()
    _logger.info("19.0.1.7.8: Employee Dashboard KPI row resize done")
