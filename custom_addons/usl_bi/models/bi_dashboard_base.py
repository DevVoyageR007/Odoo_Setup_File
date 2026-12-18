# usl_bi/models/bi_dashboard_base.py
"""Abstract base class for BI dashboards — widget registry, data source abstraction, refresh mechanism."""

import logging
from odoo import api, fields, models, _

_logger = logging.getLogger(__name__)


class BIDashboardBase(models.AbstractModel):
    _name = "usl.bi.dashboard.base"
    _description = "BI Dashboard Framework Base"

    # ── Widget Registry Methods ───────────────────────────

    @api.model
    def _get_widget_registry(self, dashboard_id=None):
        """Return registered widgets for a dashboard.

        Override in concrete dashboard implementations.
        Returns list of dicts: {title, model, domain, chart_type, query_params}
        """
        return []

    @api.model
    def _user_can_query_model(self, model_name):
        """Return True if the current user can read records from model_name."""
        if not model_name or model_name not in self.env:
            return False
        try:
            self.env[model_name].check_access("read")
            return True
        except Exception:
            return False

    @api.model
    def _get_dashboard_widgets(self, dashboard_id):
        """Fetch and compute all widget data for a dashboard instance.

        Returns a list of widget data dicts ready for rendering.
        All widgets are returned regardless of the current user's model
        access — the dashboard layout must be identical across executive
        roles.  When the user cannot query a model directly, the widget
        is computed via sudo() so the KPI still shows real data; record
        rules continue to apply on drill-down actions.
        """
        widgets = self.env["usl.bi.dashboard.widget"].search([
            ("dashboard_id", "=", dashboard_id),
            ("active", "=", True),
        ], order="sequence ASC")
        result = []
        # The REAL requesting user, captured before any sudo() escalation
        # below.  Employee-dashboard data scoping must follow this user —
        # never the sudo identity — or a normal employee would silently see
        # every employee's data on widgets they lack model read access to.
        real_user = self.env.user
        for w in widgets:
            try:
                # Isolate each widget in its own savepoint so a single SQL
                # failure (e.g., stale schema on one field) does not poison
                # the whole transaction for the entire dashboard payload.
                with self.env.cr.savepoint():
                    # First attempt: compute as the current user (respects ACLs).
                    # If the user cannot read the target model, fall back to
                    # sudo so the widget is never silently dropped — the board
                    # layout stays uniform for all exec roles.  sudo bypasses
                    # model ACLs only; employee scoping still applies via
                    # ``scoping_user``.
                    query_model = w.query_model
                    if self._user_can_query_model(query_model):
                        # Pin the native record-rule company scope to the
                        # viewer's FULL allowed-company set: the company
                        # switcher may have narrowed ``env.companies`` to a
                        # single active company, but the dashboard promises
                        # data across every company the user may access.
                        # This also keeps the plain path consistent with
                        # the sudo fallback below (company_ids scope).
                        data = w.with_context(
                            allowed_company_ids=real_user.company_ids.ids,
                        )._compute_widget_data()
                    else:
                        data = w.sudo()._compute_widget_data(
                            scoping_user=real_user,
                        )
                    result.append(data)
            except Exception as e:
                _logger.warning(
                    "Skipping widget id=%s due compute error: %s", w.id, e,
                )
        return result

    # ── Data Source Abstraction ───────────────────────────

    @api.model
    def _query_model(self, model_name, domain, fields_list, limit=1000):
        """Generic read-only query against any Odoo model.

        Used by widgets to fetch KPI data. Always runs as the current user
        so record rules apply.
        """
        if model_name not in self.env:
            _logger.warning("Model %s not available in registry", model_name)
            return []
        return self.env[model_name].search_read(
            domain, fields_list, limit=limit,
        )

    @api.model
    def _query_aggregate(self, model_name, domain, aggregate_field, operation="sum"):
        """Aggregate query: sum, avg, count, min, max over a model field.

        Uses read_group for efficient server-side aggregation (Odoo ORM)
        instead of loading all matching records into memory.  This is
        important for high-cardinality models such as account.move.line
        where a naive search() + mapped() + sum() would fetch every row.
        """
        if model_name not in self.env:
            return 0

        if operation == "count":
            return self.env[model_name].search_count(domain)

        # Map the BI operation to an Odoo read_group aggregate prefix.
        # Odoo 19 ``_read_group`` returns list[tuple] — with no groupby
        # there is exactly one tuple holding the aggregate values in
        # order, so read the aggregate positionally. (Dict access raised
        # AttributeError on every call and silently fell back to
        # in-memory aggregation.)
        try:
            result = self.env[model_name]._read_group(
                domain,
                [],
                [f"{operation}:{aggregate_field}"],
            )
            if result and result[0] and result[0][0] is not None:
                return result[0][0]
        except Exception:
            # Fall back to in-memory aggregation if _read_group is
            # not supported for this model / field combination.
            _logger.debug(
                "_read_group failed for %s, falling back to in-memory",
                model_name,
            )
            records = self.env[model_name].search(domain)
            if operation == "sum":
                return sum(records.mapped(aggregate_field) or [0.0])
            if operation == "avg":
                vals = records.mapped(aggregate_field) or [0.0]
                return sum(vals) / len(vals) if vals else 0.0
            if operation == "min":
                vals = records.mapped(aggregate_field) or [0]
                return min(vals) if vals else 0
            if operation == "max":
                vals = records.mapped(aggregate_field) or [0]
                return max(vals) if vals else 0

        return 0

    # ── Data Freshness ────────────────────────────────────

    @api.model
    def _check_data_freshness(self, model_name, max_age_hours=2):
        """Check if cached data for model is fresh.

        Returns (is_fresh: bool, last_synced: datetime|None).
        """
        if model_name == "usl.devlake.dora.cache":
            cache = self.env[model_name].sudo().search(
                [], order="last_synced DESC", limit=1
            )
            if cache and cache.last_synced:
                from datetime import timedelta
                age = fields.Datetime.now() - cache.last_synced
                return age < timedelta(hours=max_age_hours), cache.last_synced
        return True, None
