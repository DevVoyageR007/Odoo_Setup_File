/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component, useState, onWillStart, onMounted, onWillUnmount, onPatched } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";
import { loadBundle } from "@web/core/assets";
import { standardActionServiceProps } from "@web/webclient/actions/action_service";

const DASHBOARD_TYPE_LABELS = {
    executive: "Executive",
    management: "Management",
    financial: "Financial",
    project: "Project",
    sales: "Sales",
    hr: "Human Resources",
    engineering_dora: "Engineering DORA",
    saas: "SaaS",
    customer_success: "Customer Success",
    practice_scorecard: "Practice Scorecard",
    programme: "Programme",
    purchase: "Purchase",
    inventory: "Inventory",
    crm: "CRM",
    employee: "Employee",
    portal_client: "Client Portal",
    portal_vendor: "Vendor Portal",
    system_health: "System Health",
    custom: "Custom",
    smart_home: "Role-Based Home",
};

/**
 * BI Dashboard Renderer — Professional, interactive KPI dashboard
 *
 * Features:
 *   - Real-time data from Odoo models via RPC
 *   - KPI cards with trend indicators (sparklines, % change arrows)
 *   - Bar, Line, Area, Pie, Donut charts via Chart.js 4
 *   - Progress bars, Status summaries, Activity timelines
 *   - Dynamic EM filter from server
 *   - Configurable auto-refresh (30s–15min)
 *   - Drill-down to source records
 *   - Stale-data detection with visual indicator
 *   - Responsive 4-column → 1-column grid
 *   - Dark glass theme with automatic light/dark adaptation
 *
 * Chart.js is loaded via Odoo 19's standard bundle loader
 * (loadBundle("web.chartjs_lib")) — the same mechanism used by
 * the native graph view, gauge field, and journal dashboard graph.
 */
export class BIDashboardRenderer extends Component {
    static template = "usl_bi.DashboardRenderer";
    static props = {
        ...standardActionServiceProps,
        dashboard_id: { type: Number, optional: true },
        dashboard_type: { type: String, optional: true },
    };

    static extractProps(action) {
        const params = action.params || {};
        return {
            dashboard_id: params.dashboard_id || undefined,
            dashboard_type: params.dashboard_type || undefined,
        };
    }

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.actionService = useService("action");

        // Chart.js instance registry for proper lifecycle management
        this._chartInstances = {};
        this._chartJsReady = false;
        this._sparklineInstances = {};
        this._autoRefreshTimer = null;

        this.state = useState({
            dashboardId: null,
            dashboardName: "",
            dashboardType: "",
            dashboardTypeLabel: "",
            widgets: [],
            loading: true,
            error: null,
            accessDenied: false,
            widgetStats: { total: 0, stale: 0, kpi: 0, charts: 0 },
            lastRefreshed: null,
            // Auto-refresh
            autoRefresh: false,
            autoRefreshInterval: 60, // seconds
            // Date range filter (optional)
            dateRangeEnabled: false,
            dateFrom: "",
            dateTo: "",
        });

        onWillStart(async () => {
            await this._ensureChartJs();
            await this.initDashboard();
        });

        // Render charts after every OWL patch cycle — guarantees canvas
        // elements exist in the DOM (unlike setTimeout-based approaches).
        onPatched(() => {
            if (!this.state.loading) {
                this._renderAllCharts();
                this._renderAllSparklines();
            }
        });

        onMounted(() => {
            this._renderAllCharts();
            this._renderAllSparklines();
        });

        onWillUnmount(() => {
            this._destroyAllCharts();
            this._destroyAllSparklines();
            this._stopAutoRefresh();
        });
    }

    // ═══════════════════════════════════════════════════════════
    // Chart.js lazy-load & configuration
    // ═══════════════════════════════════════════════════════════

    async _ensureChartJs() {
        if (this._chartJsReady) return;
        if (typeof window.Chart !== "undefined") {
            this._chartJsReady = true;
            this._registerChartDefaults();
            return;
        }
        try {
            // Use the standard Odoo 19 bundle loader (same as graph_renderer, gauge_field, etc.)
            await loadBundle("web.chartjs_lib");
            if (typeof window.Chart !== "undefined") {
                this._registerChartDefaults();
                this._chartJsReady = true;
            }
        } catch (e) {
            // Chart.js not available — chart widgets will show fallback numbers
        }
    }

    _registerChartDefaults() {
        // NO-OP: We do NOT modify global Chart.defaults.
        // Chart theming is applied per-instance via _getChartThemeColors()
        // which reads CSS custom properties from the dashboard DOM.
        // This keeps BI charts theme-independent and prevents them from
        // affecting Chart.js instances created by other Odoo modules.
    }

    /**
     * Read chart theme colors from the active theme's Bootstrap CSS variables
     * (set on body by the theme) and the BI dashboard's own custom properties.
     * Returns an object suitable for spreading into Chart.js config options.
     */
    _getChartThemeColors() {
        // Sensible light-theme defaults — theme overrides via CSS variables
        var defaults = {
            textColor: "#1a1a2e",
            gridColor: "#e5e7eb",
            tooltipBg: "#ffffff",
            tooltipTitleColor: "#1a1a2e",
            tooltipBodyColor: "#4b5563",
            tooltipBorderColor: "#e5e7eb",
            legendColor: "#6b7280",
            tickColor: "#6b7280",
        };

        try {
            // Read from body (theme sets Bootstrap vars there)
            var bodyStyle = getComputedStyle(document.body);
            // Read from BI dashboard root (per-instance overrides)
            var el = document.querySelector(".usl-bi-dashboard");
            var dashStyle = el ? getComputedStyle(el) : null;

            // Resolve each color: dashboard prop → body Bootstrap var → default
            var resolve = function(dashProp, bodyProp, fallback) {
                if (dashStyle) {
                    var v = dashStyle.getPropertyValue(dashProp).trim();
                    if (v && v !== "") return v;
                }
                if (bodyStyle) {
                    var v2 = bodyStyle.getPropertyValue(bodyProp).trim();
                    if (v2 && v2 !== "") return v2;
                }
                return fallback;
            };

            defaults.textColor = resolve("--usl-bi-text", "--bs-body-color", defaults.textColor);
            defaults.tooltipTitleColor = defaults.textColor;
            defaults.legendColor = resolve("--usl-bi-text-muted", "--bs-secondary-color", defaults.legendColor);
            defaults.tickColor = defaults.legendColor;
            defaults.tooltipBodyColor = defaults.legendColor;
            defaults.gridColor = resolve("--usl-bi-border", "--bs-border-color", defaults.gridColor);
            defaults.tooltipBorderColor = defaults.gridColor;
            defaults.tooltipBg = resolve("--usl-bi-bg-dropdown", "--bs-card-bg", defaults.tooltipBg);

        } catch (_e) { /* fall back to defaults */ }

        return defaults;
    }

    // ═══════════════════════════════════════════════════════════
    // Dashboard lifecycle
    // ═══════════════════════════════════════════════════════════

    async initDashboard() {
        const id = await this.resolveId();
        if (!id) {
            this.state.loading = false;
            this.state.error = "No dashboard found. Please configure a BI Dashboard first (Business Intelligence > All Dashboards).";
            return;
        }
        this.state.dashboardId = id;
        await this.loadMeta();
        const access = await this.orm.call(
            "usl.bi.dashboard", "check_dashboard_access", [id]
        );
        if (access && access.allowed === false) {
            this.state.loading = false;
            this.state.accessDenied = true;
            this.state.error = "You do not have permission to view this dashboard.";
            return;
        }
        await this.loadWidgets();
    }

    async resolveId() {
        if (this.props.dashboard_id) return this.props.dashboard_id;

        if (this.props.dashboard_type) {
            // Smart home: resolve user's role-appropriate dashboard on the server
            if (this.props.dashboard_type === "smart_home") {
                try {
                    const result = await this.orm.call(
                        "usl.bi.dashboard", "action_smart_home", []
                    );
                    if (result && result.params && result.params.dashboard_id) {
                        return result.params.dashboard_id;
                    }
                } catch (e) { /* fall through */ }
            }
            try {
                const id = await this.orm.call(
                    "usl.bi.dashboard", "get_dashboard_by_type",
                    [this.props.dashboard_type]
                );
                if (id) return id;
            } catch (e) { /* fall through */ }
        }

        // Try action params
        try {
            const params = this.env?.config?.params;
            if (params) {
                if (params.dashboard_id) return params.dashboard_id;
                if (params.dashboard_type) {
                    const id = await this.orm.call(
                        "usl.bi.dashboard", "get_dashboard_by_type",
                        [params.dashboard_type]
                    );
                    if (id) return id;
                }
            }
        } catch (e) { /* fall through */ }

        // Ultimate fallback: try executive dashboard
        try {
            const id = await this.orm.call(
                "usl.bi.dashboard", "get_dashboard_by_type",
                ["executive"]
            );
            if (id) return id;
        } catch (e) { /* fall through */ }

        return null;
    }

    async loadMeta() {
        try {
            const [record] = await this.orm.read(
                "usl.bi.dashboard",
                [this.state.dashboardId],
                ["name", "dashboard_type"]
            );
            if (record) {
                this.state.dashboardName = record.name;
                this.state.dashboardType = record.dashboard_type;
                this.state.dashboardTypeLabel =
                    DASHBOARD_TYPE_LABELS[record.dashboard_type] || record.dashboard_type;
            }
        } catch (e) {
            // Non-critical
        }
    }

    _updateWidgetStats() {
        const widgets = this.state.widgets || [];
        const chartTypes = ["bar", "line", "area", "pie", "donut"];
        this.state.widgetStats = {
            total: widgets.length,
            stale: widgets.filter(function (w) { return w.is_stale; }).length,
            kpi: widgets.filter(function (w) {
                return w.chart_type === "number" || w.chart_type === "gauge";
            }).length,
            charts: widgets.filter(function (w) {
                return chartTypes.indexOf(w.chart_type) >= 0;
            }).length,
        };
    }

    async loadWidgets() {
        this.state.loading = true;
        this.state.error = null;
        this._destroyAllCharts();
        this._destroyAllSparklines();
        try {
            const result = await this.orm.call(
                "usl.bi.dashboard",
                "get_dashboard_widget_data",
                [this.state.dashboardId]
            );
            this.state.widgets = result || [];
            this.state.lastRefreshed = new Date().toLocaleString();
            this._updateWidgetStats();
        } catch (e) {
            this.state.error = e.message || "Unknown error loading widgets";
            this.notification.add(
                "Failed to load dashboard widgets: " + (e.message || "Unknown error"),
                { type: "danger" }
            );
        } finally {
            this.state.loading = false;
            // Chart/sparkline rendering is handled by onPatched after OWL
            // patches the DOM with new canvas elements.
        }
    }

    // ═══════════════════════════════════════════════════════════
    // Chart rendering
    // ═══════════════════════════════════════════════════════════

    _renderAllCharts() {
        if (!this._chartJsReady) return;
        var self = this;
        this.state.widgets.forEach(function (widget) {
            var chartTypes = ["bar", "line", "area", "pie", "donut"];
            if (widget.chart_data && widget.chart_data.length > 0 && chartTypes.indexOf(widget.chart_type) >= 0) {
                self._renderChart(widget);
            }
        });
    }

    _renderChart(widget) {
        var Chart = window.Chart;
        if (!Chart) return;

        var canvasId = "usl_bi_chart_" + widget.id;
        var canvas = document.getElementById(canvasId);
        if (!canvas) return;

        // Destroy previous instance if any
        if (this._chartInstances[widget.id]) {
            this._chartInstances[widget.id].destroy();
            delete this._chartInstances[widget.id];
        }

        var ctx = canvas.getContext("2d");
        if (!ctx) return;

        var labels = widget.chart_data.map(function (d) { return d.label; });
        var values = widget.chart_data.map(function (d) { return d.value; });
        var accentColor = widget.color || "#06bea0";

        var bgColors = this._generateColors(widget.chart_data.length, accentColor, 0.7);
        var borderColors = this._generateColors(widget.chart_data.length, accentColor, 1.0);

        var config = this._getChartConfig(widget, labels, values, bgColors, borderColors, accentColor);
        if (!config) return;

        try {
            this._chartInstances[widget.id] = new Chart(ctx, config);
        } catch (e) {
            // Chart rendering failed silently — number display is still visible
        }
    }

    _getChartConfig(widget, labels, values, bgColors, borderColors, accentColor) {
        var chartType = widget.chart_type;
        var self = this;

        // Per-chart theme colors — read from CSS custom properties on the dashboard
        var tc = this._getChartThemeColors();

        var commonOptions = {
            responsive: true,
            maintainAspectRatio: false,
            animation: { duration: 600, easing: "easeOutQuart" },
            interaction: {
                mode: "index",
                intersect: false,
            },
            // Per-chart color/typography (no global Chart.defaults pollution)
            color: tc.textColor,
            borderColor: tc.gridColor,
            font: { family: "inherit" },
            plugins: {
                legend: {
                    display: chartType === "pie" || chartType === "donut",
                    position: "bottom",
                    labels: {
                        color: tc.legendColor,
                        usePointStyle: true,
                        pointStyleWidth: 8,
                        padding: 16,
                    },
                },
                tooltip: {
                    backgroundColor: tc.tooltipBg,
                    titleColor: tc.tooltipTitleColor,
                    bodyColor: tc.tooltipBodyColor,
                    borderColor: tc.tooltipBorderColor,
                    borderWidth: 1,
                    cornerRadius: 12,
                    padding: 12,
                },
            },
        };
        // Theme-aware scale defaults (merged into each chart type below)
        var themeScales = {
            x: {
                grid: { display: false },
                ticks: {
                    maxRotation: 45,
                    minRotation: 0,
                    font: { size: 10 },
                    color: tc.tickColor,
                },
            },
            y: {
                beginAtZero: true,
                grace: "5%",
                grid: { color: tc.gridColor },
                ticks: {
                    font: { size: 10 },
                    color: tc.tickColor,
                    callback: self._formatAxisValue,
                },
            },
        };

        // ── Bar chart ──────────────────────────────────────
        if (chartType === "bar") {
            return {
                type: "bar",
                data: {
                    labels: labels,
                    datasets: [{
                        label: widget.title,
                        data: values,
                        backgroundColor: bgColors,
                        borderColor: borderColors,
                        borderWidth: 1,
                        borderRadius: 8,
                        borderSkipped: false,
                        hoverBorderWidth: 2,
                    }],
                },
                options: Object.assign({}, commonOptions, {
                    scales: themeScales,
                }),
            };
        }

        // ── Line chart ─────────────────────────────────────
        if (chartType === "line") {
            return {
                type: "line",
                data: {
                    labels: labels,
                    datasets: [{
                        label: widget.title,
                        data: values,
                        borderColor: accentColor,
                        backgroundColor: self._hexToRgba(accentColor, 0.12),
                        borderWidth: 2.5,
                        pointRadius: 3,
                        pointHoverRadius: 7,
                        pointBackgroundColor: accentColor,
                        pointBorderColor: "#fff",
                        pointBorderWidth: 2,
                        tension: 0.35,
                        fill: false,
                    }],
                },
                options: Object.assign({}, commonOptions, {
                    scales: themeScales,
                }),
            };
        }

        // ── Area chart ─────────────────────────────────────
        if (chartType === "area") {
            var gradientCtx = document.getElementById("usl_bi_chart_" + widget.id);
            var gradient = null;
            if (gradientCtx) {
                var gctx = gradientCtx.getContext("2d");
                gradient = gctx.createLinearGradient(0, 0, 0, gradientCtx.height || 200);
                gradient.addColorStop(0, self._hexToRgba(accentColor, 0.4));
                gradient.addColorStop(0.5, self._hexToRgba(accentColor, 0.12));
                gradient.addColorStop(1, self._hexToRgba(accentColor, 0.02));
            }
            return {
                type: "line",
                data: {
                    labels: labels,
                    datasets: [{
                        label: widget.title,
                        data: values,
                        borderColor: accentColor,
                        backgroundColor: gradient || self._hexToRgba(accentColor, 0.2),
                        borderWidth: 2.5,
                        pointRadius: 2,
                        pointHoverRadius: 6,
                        pointBackgroundColor: accentColor,
                        pointBorderColor: "#fff",
                        pointBorderWidth: 2,
                        tension: 0.4,
                        fill: true,
                    }],
                },
                options: Object.assign({}, commonOptions, {
                    scales: themeScales,
                }),
            };
        }

        // ── Pie chart ──────────────────────────────────────
        if (chartType === "pie") {
            var pieColors = this._generateDistinctColors(widget.chart_data.length);
            return {
                type: "pie",
                data: {
                    labels: labels,
                    datasets: [{
                        label: widget.title,
                        data: values,
                        backgroundColor: pieColors,
                        borderColor: tc.tooltipBg,
                        borderWidth: 2,
                        hoverBorderColor: tc.tooltipBorderColor,
                        hoverBorderWidth: 3,
                    }],
                },
                options: Object.assign({}, commonOptions, {
                    plugins: {
                        legend: {
                            display: true,
                            position: "bottom",
                            labels: {
                                padding: 16,
                                usePointStyle: true,
                                pointStyleWidth: 10,
                                font: { size: 10 },
                            },
                        },
                        tooltip: {
                            callbacks: {
                                label: function (ctx) {
                                    var total = ctx.dataset.data.reduce(function (a, b) { return a + b; }, 0);
                                    var pct = total > 0 ? Math.round(ctx.parsed * 100 / total) : 0;
                                    return " " + ctx.label + ": " + ctx.parsed.toLocaleString() + " (" + pct + "%)";
                                },
                            },
                        },
                    },
                }),
            };
        }

        // ── Donut chart ────────────────────────────────────
        if (chartType === "donut") {
            var donutColors = this._generateDistinctColors(widget.chart_data.length);
            return {
                type: "doughnut",
                data: {
                    labels: labels,
                    datasets: [{
                        label: widget.title,
                        data: values,
                        backgroundColor: donutColors,
                        borderColor: tc.tooltipBg,
                        borderWidth: 2,
                        hoverBorderColor: tc.tooltipBorderColor,
                        hoverBorderWidth: 3,
                    }],
                },
                options: Object.assign({}, commonOptions, {
                    cutout: "60%",
                    plugins: {
                        legend: {
                            display: true,
                            position: "bottom",
                            labels: {
                                padding: 16,
                                usePointStyle: true,
                                pointStyleWidth: 10,
                                font: { size: 10 },
                            },
                        },
                        tooltip: {
                            callbacks: {
                                label: function (ctx) {
                                    var total = ctx.dataset.data.reduce(function (a, b) { return a + b; }, 0);
                                    var pct = total > 0 ? Math.round(ctx.parsed * 100 / total) : 0;
                                    return " " + ctx.label + ": " + ctx.parsed.toLocaleString() + " (" + pct + "%)";
                                },
                            },
                        },
                    },
                }),
            };
        }

        return null;
    }

    _formatAxisValue(val) {
        if (val >= 1000000) return (val / 1000000).toFixed(1) + "M";
        if (val >= 1000) return (val / 1000).toFixed(1) + "K";
        if (Number.isInteger(val)) return val.toString();
        return val.toFixed(1);
    }

    // ═══════════════════════════════════════════════════════════
    // Sparkline rendering (mini inline trend charts)
    // ═══════════════════════════════════════════════════════════

    _renderAllSparklines() {
        var self = this;
        this.state.widgets.forEach(function (widget) {
            if (widget.trend && widget.trend.sparkline && widget.trend.sparkline.length > 0) {
                self._renderSparkline(widget);
            }
        });
    }

    _renderSparkline(widget) {
        var canvasId = "usl_bi_sparkline_" + widget.id;
        var canvas = document.getElementById(canvasId);
        if (!canvas) return;

        if (this._sparklineInstances[widget.id]) {
            this._sparklineInstances[widget.id].destroy();
            delete this._sparklineInstances[widget.id];
        }

        var ctx = canvas.getContext("2d");
        if (!ctx) return;

        var data = widget.trend.sparkline;
        var labels = data.map(function (d) { return d.label; });
        var values = data.map(function (d) { return d.value; });
        var direction = widget.trend.direction;
        var color = direction === "up" ? "#16a34a" : direction === "down" ? "#dc2626" : "#6b7280";

        try {
            this._sparklineInstances[widget.id] = new window.Chart(ctx, {
                type: "line",
                data: {
                    labels: labels,
                    datasets: [{
                        data: values,
                        borderColor: color,
                        backgroundColor: this._hexToRgba(color, 0.1),
                        borderWidth: 1.5,
                        pointRadius: 0,
                        pointHoverRadius: 3,
                        tension: 0.4,
                        fill: true,
                    }],
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    animation: { duration: 400 },
                    plugins: {
                        legend: { display: false },
                        tooltip: { enabled: false },
                    },
                    scales: {
                        x: { display: false },
                        y: { display: false, beginAtZero: true },
                    },
                    elements: {
                        line: { borderWidth: 1.5 },
                    },
                },
            });
        } catch (e) {
            // Sparkline failed silently — KPI number is still visible
        }
    }

    _destroyAllSparklines() {
        var self = this;
        Object.keys(this._sparklineInstances).forEach(function (key) {
            try {
                self._sparklineInstances[key].destroy();
            } catch (e) { /* ignore */ }
        });
        this._sparklineInstances = {};
    }

    // ═══════════════════════════════════════════════════════════
    // Color utilities
    // ═══════════════════════════════════════════════════════════

    _generateColors(count, accentHex, alpha) {
        var colors = [];
        var baseRgb = this._hexToRgb(accentHex) || [6, 190, 160];
        for (var i = 0; i < count; i++) {
            var t = count > 1 ? i / (count - 1) : 0.5;
            var hueShift = (t - 0.5) * 40;
            var rgb = this._shiftHue(baseRgb, hueShift);
            colors.push("rgba(" + rgb.join(",") + "," + alpha + ")");
        }
        return colors;
    }

    _generateDistinctColors(count) {
        var palette = [
            "#06bea0", "#2563eb", "#7c3aed", "#db2777", "#dc2626",
            "#ea580c", "#f59e0b", "#16a34a", "#0891b2", "#6366f1",
            "#a855f7", "#ec4899", "#14b8a6", "#84cc16", "#eab308",
        ];
        var result = [];
        for (var i = 0; i < count; i++) {
            result.push(palette[i % palette.length]);
        }
        return result;
    }

    _hexToRgb(hex) {
        if (!hex) return null;
        var h = hex.replace("#", "");
        if (h.length === 3) {
            h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
        }
        if (h.length !== 6) return null;
        return [
            parseInt(h.substring(0, 2), 16),
            parseInt(h.substring(2, 4), 16),
            parseInt(h.substring(4, 6), 16),
        ];
    }

    _hexToRgba(hex, alpha) {
        var rgb = this._hexToRgb(hex);
        if (!rgb) return "rgba(6, 190, 160, " + alpha + ")";
        return "rgba(" + rgb.join(",") + "," + alpha + ")";
    }

    _shiftHue(rgb, degrees) {
        var r = rgb[0] / 255, g = rgb[1] / 255, b = rgb[2] / 255;
        var max = Math.max(r, g, b), min = Math.min(r, g, b);
        var h = 0, s = 0, l = (max + min) / 2;

        if (max !== min) {
            var d = max - min;
            s = l > 0.5 ? d / (2 - max - min) : d / (max + min);
            if (max === r) {
                h = ((g - b) / d + (g < b ? 6 : 0)) / 6;
            } else if (max === g) {
                h = ((b - r) / d + 2) / 6;
            } else {
                h = ((r - g) / d + 4) / 6;
            }
        }

        h = (h * 360 + degrees + 360) % 360 / 360;

        function hue2rgb(p, q, t) {
            if (t < 0) t += 1;
            if (t > 1) t -= 1;
            if (t < 1 / 6) return p + (q - p) * 6 * t;
            if (t < 1 / 2) return q;
            if (t < 2 / 3) return p + (q - p) * (2 / 3 - t) * 6;
            return p;
        }

        if (s === 0) {
            var v = Math.round(l * 255);
            return [v, v, v];
        }
        var q = l < 0.5 ? l * (1 + s) : l + s - l * s;
        var p = 2 * l - q;
        return [
            Math.round(hue2rgb(p, q, h + 1 / 3) * 255),
            Math.round(hue2rgb(p, q, h) * 255),
            Math.round(hue2rgb(p, q, h - 1 / 3) * 255),
        ];
    }

    _destroyAllCharts() {
        var self = this;
        Object.keys(this._chartInstances).forEach(function (key) {
            try {
                self._chartInstances[key].destroy();
            } catch (e) { /* ignore */ }
        });
        this._chartInstances = {};
    }

    // ═══════════════════════════════════════════════════════════
    // Auto-refresh
    // ═══════════════════════════════════════════════════════════

    toggleAutoRefresh() {
        this.state.autoRefresh = !this.state.autoRefresh;
        if (this.state.autoRefresh) {
            this._startAutoRefresh();
        } else {
            this._stopAutoRefresh();
        }
    }

    _startAutoRefresh() {
        this._stopAutoRefresh();
        var self = this;
        this._autoRefreshTimer = setInterval(function () {
            self.loadWidgets();
        }, (self.state.autoRefreshInterval || 60) * 1000);
    }

    _stopAutoRefresh() {
        if (this._autoRefreshTimer) {
            clearInterval(this._autoRefreshTimer);
            this._autoRefreshTimer = null;
        }
    }

    // ═══════════════════════════════════════════════════════════
    // User interactions
    // ═══════════════════════════════════════════════════════════

    onWidgetClick(widget) {
        if (widget.drill_down_action_data) {
            this.actionService.doAction(widget.drill_down_action_data).catch(
                this._handleDrillDownError.bind(this, widget)
            );
            return;
        }
        if (widget.model && widget.domain) {
            var domain;
            try {
                domain = typeof widget.domain === "string"
                    ? JSON.parse(widget.domain)
                    : widget.domain;
            } catch (e) {
                domain = [];
            }
            // Odoo 19 _preprocessAction requires action.views to be defined
            // for ir.actions.act_window.  Provide BOTH list and form views so
            // that a drill-down list opens AND its records can be opened /
            // edited (a list-only action leaves the rows unclickable).
            this.actionService.doAction({
                type: "ir.actions.act_window",
                name: widget.title + " — Details",
                res_model: widget.model,
                view_mode: "list,form",
                views: [[false, "list"], [false, "form"]],
                domain: domain,
                target: "current",
            }, {
                viewType: "list",
            }).catch(this._handleDrillDownError.bind(this, widget));
        }
    }

    _handleDrillDownError(widget, error) {
        this.notification.add(
            'Cannot open details for "' + widget.title +
            '": the target model may be unavailable. ' +
            (error.message || ""),
            { type: "warning" }
        );
    }

    onRefresh() {
        this.loadWidgets();
    }

    getDashboardTypeLabel(type) {
        return DASHBOARD_TYPE_LABELS[type] || type || "";
    }

    onAutoRefreshIntervalChange(ev) {
        var val = parseInt(ev.target.value, 10);
        if (val > 0) {
            this.state.autoRefreshInterval = val;
            if (this.state.autoRefresh) {
                this._startAutoRefresh();
            }
        }
    }
}

registry.category("actions").add("usl_bi_dashboard_renderer", BIDashboardRenderer);
