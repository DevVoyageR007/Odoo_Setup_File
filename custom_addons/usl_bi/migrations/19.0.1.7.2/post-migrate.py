"""Post-migration for usl_bi 19.0.1.7.2.

Cleans up the Financial Dashboard on databases that were installed before
this fix:

  1. Removes the three legacy widget records (widget_fin_revenue,
     widget_fin_ar, widget_fin_ap).  These were declared in dashboard_data.xml
     without proper YTD / aging filters and without ``aggregate_field``, so
     the KPI rendered a meaningless record *count* (e.g. "1") instead of the
     residual amount.  Their replacements (widget_fin_revenue_ytd,
     widget_fin_ar_aging, widget_fin_ap_aging) are still defined in the XML and
     stay in place.

  2. Patches the surviving AR/AP Aging widgets to actually filter on
     ``invoice_date_due`` (falling back to ``invoice_date``) older than 90 days
     ago.  Without the patch the tile sums *all* outstanding residual amounts
     instead of the > 90-day bucket that the title advertises.

  3. Updates the "Draft Invoices" widget to also cover posted-but-unpaid
     customer invoices, and renames it to "Unpaid Invoices" so the label
     matches reality.

  4. Refreshes cached KPI values for every affected widget so the dashboard
     shows correct numbers immediately after ``-u usl_bi``.

Runs *post*-migrate because the new XML ``<delete>`` / ``<record>`` tags are
applied to the live widget records before this hook fires.  All operations are
idempotent and safe on fresh installs (no-ops when the legacy xmlids do not
exist).
"""

import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


# Legacy xmlids declared in dashboard_data.xml pre-19.0.1.7.2 — removed from
# the XML in this release.  Listed explicitly so we can target the deletion
# precisely without touching freshly-created replacements.
LEGACY_WIDGET_XMLIDS = (
    "usl_bi.widget_fin_revenue",
    "usl_bi.widget_fin_ar",
    "usl_bi.widget_fin_ap",
)


# New XML-defined domains for the three patched widgets.  Stored exactly as
# the model's ``query_domain`` / ``drill_down_domain`` Char fields keep them
# (JSON-style list-of-tuples string).  ``__90_DAYS_AGO__`` is resolved against
# ``date.today()`` by ``BIDashboardWidget._resolve_domain()`` at compute time.
AGING_DOMAIN = (
    '["&",("move_type","=","out_invoice"),("state","=","posted"),'
    '("payment_state","!=","paid"),"|",'
    '("invoice_date_due","<","__90_DAYS_AGO__"),'
    '("invoice_date_due","=",False),'
    '("invoice_date","<","__90_DAYS_AGO__")]'
)
AP_AGING_DOMAIN = (
    '["&",("move_type","=","in_invoice"),("state","=","posted"),'
    '("payment_state","!=","paid"),"|",'
    '("invoice_date_due","<","__90_DAYS_AGO__"),'
    '("invoice_date_due","=",False),'
    '("invoice_date","<","__90_DAYS_AGO__")]'
)

# "Unpaid Invoices" — drafts plus posted-but-unpaid customer invoices.
# ``out_refund`` is included so credit notes that have not been reconciled
# also show up in the open AR queue.
UNPAID_DOMAIN = (
    '["&",("move_type","in",["out_invoice","out_refund"]),"|",'
    '("state","=","draft"),'
    '"&",("state","=","posted"),("payment_state","!=","paid")]'
)

# Domains keyed by widget xmlid for the per-widget refresh at the end.
PATCHED_DOMAINS = {
    "usl_bi.widget_fin_ar_aging": (AGING_DOMAIN, AGING_DOMAIN),
    "usl_bi.widget_fin_ap_aging": (AP_AGING_DOMAIN, AP_AGING_DOMAIN),
    "usl_bi.widget_fin_draft_invoices": (UNPAID_DOMAIN, UNPAID_DOMAIN),
}

# Widgets that need cached data recomputed after the patch — XML's update
# changes ``query_domain`` / ``drill_down_domain`` but the cached floats stay
# stale until ``_compute_widget_data`` runs.
REFRESH_XMLIDS = (
    "usl_bi.widget_fin_revenue_ytd",
    "usl_bi.widget_fin_expenses_ytd",
    "usl_bi.widget_fin_net_income",
    "usl_bi.widget_fin_bank_balance",
    "usl_bi.widget_fin_ar_aging",
    "usl_bi.widget_fin_ap_aging",
    "usl_bi.widget_fin_unreconciled",
    "usl_bi.widget_fin_draft_invoices",
)


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    Widget = env["usl.bi.dashboard.widget"].sudo()
    IMD = env["ir.model.data"].sudo()

    # ── 1. Drop legacy widget records ────────────────────────────────────
    for xmlid in LEGACY_WIDGET_XMLIDS:
        rec = env.ref(xmlid, raise_if_not_found=False)
        if not rec:
            continue
        rec_id = rec.id
        rec.unlink()
        _logger.info("usl_bi 19.0.1.7.2: removed legacy widget %s (id=%s)", xmlid, rec_id)

    # ── 2 + 3. Patch domains of surviving widgets ────────────────────────
    for xmlid, (query_domain, drill_domain) in PATCHED_DOMAINS.items():
        imd = IMD.search([
            ("module", "=", "usl_bi"),
            ("name", "=", xmlid.split(".", 1)[1]),
        ], limit=1)
        if not imd:
            continue
        widget = Widget.browse(imd.res_id)
        if not widget.exists():
            continue
        updates = {}
        if widget.query_domain != query_domain:
            updates["query_domain"] = query_domain
        # ``drill_down_domain`` lives on the same record — keep in sync so
        # the drill-down list view opens the right records.
        if widget.drill_down_domain != drill_domain:
            updates["drill_down_domain"] = drill_domain
        # Match the title to the new semantics so the UI doesn't keep
        # calling an "Unpaid Invoices" tile "Draft Invoices".
        if (
            xmlid == "usl_bi.widget_fin_draft_invoices"
            and widget.title != "Unpaid Invoices"
        ):
            updates["title"] = "Unpaid Invoices"
        if updates:
            widget.write(updates)
            _logger.info(
                "usl_bi 19.0.1.7.2: patched %s (%s)",
                xmlid, ", ".join(sorted(updates)),
            )

    # ── 4. Refresh cached KPIs so the dashboard shows new values immediately
    # ──    without requiring a manual "Refresh" click.
    for xmlid in REFRESH_XMLIDS:
        imd = IMD.search([
            ("module", "=", "usl_bi"),
            ("name", "=", xmlid.split(".", 1)[1]),
        ], limit=1)
        if not imd:
            continue
        widget = Widget.browse(imd.res_id)
        if widget.exists():
            try:
                widget._compute_widget_data()
            except Exception as exc:  # pragma: no cover - defensive
                _logger.warning(
                    "usl_bi 19.0.1.7.2: refresh failed for %s: %s", xmlid, exc,
                )
