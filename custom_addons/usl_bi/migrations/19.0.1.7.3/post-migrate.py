"""Post-migration for usl_bi 19.0.1.7.3.

Bento layout for the Financial Dashboard: Net Income (YTD) and Bank Balance
become *tall* (double-height) widgets so the grid packs without blank cells —

    Row 1: Revenue    | Expenses  | Net Income ▓ | Bank Bal ▓
    Row 2: AR Aging   | AP Aging  | Income  (cont)| Balance(cont)
    Row 3: Unreconcil | Unpaid    | [ Revenue trend chart — fills the rest ]

The widget records live in a ``noupdate="1"`` data block, so the new
``<field name="height">tall</field>`` values in dashboard_data.xml only apply
on fresh installs.  This hook writes them on databases installed before
19.0.1.7.3.

Layout-only change: no cached KPI value needs recompute (``height`` is read
live by ``_compute_widget_data``'s result dict, not from the cached JSON).
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

# Financial Dashboard widgets promoted to double-height in this version.
TALL_WIDGET_XMLIDS = (
    "usl_bi.widget_fin_net_income",
    "usl_bi.widget_fin_bank_balance",
)


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})

    for xmlid in TALL_WIDGET_XMLIDS:
        widget = env.ref(xmlid, raise_if_not_found=False)
        if not widget or not widget.exists():
            continue
        if widget.height != "tall":
            widget.height = "tall"
            _logger.info("usl_bi 19.0.1.7.3: set height=tall on %s", xmlid)
