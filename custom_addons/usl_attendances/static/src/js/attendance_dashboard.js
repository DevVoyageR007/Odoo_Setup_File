/** @odoo-module **/

import { registry } from "@web/core/registry";
import { Component, useState, onWillStart, onWillUnmount, onWillUpdateProps, onMounted, useRef } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

// ═══════════════════════════════════════════════════════════════════════════
// Helpers
// ═══════════════════════════════════════════════════════════════════════════

function formatRelativeTime(isoString) {
    if (!isoString) return "";
    const now = new Date();
    const then = new Date(isoString);
    const diffSec = Math.floor((now - then) / 1000);
    if (diffSec < 10) return "just now";
    if (diffSec < 60) return `${diffSec}s ago`;
    const diffMin = Math.floor(diffSec / 60);
    if (diffMin < 60) return `${diffMin}m ago`;
    const diffHr = Math.floor(diffMin / 60);
    if (diffHr < 24) return `${diffHr}h ago`;
    const diffDay = Math.floor(diffHr / 24);
    if (diffDay < 30) return `${diffDay}d ago`;
    return then.toLocaleDateString();
}

function formatTime12h(timeStr) {
    // "17:47:00" or "17:47" → "5:47 PM"
    if (!timeStr) return "";
    const parts = String(timeStr).split(":");
    const h = parseInt(parts[0], 10);
    const m = parseInt(parts[1], 10);
    if (isNaN(h) || isNaN(m)) return timeStr;
    const suffix = h < 12 ? "AM" : "PM";
    const hour = h % 12 || 12;
    return hour + ":" + String(m).padStart(2, "0") + " " + suffix;
}

function punchIcon(punchType) {
    const map = {
        check_in: "→", check_out: "←",
        break_out: "☕", break_in: "☕",
        overtime_in: "⚡", overtime_out: "⚡",
        leave: "🌴",
    };
    return map[punchType] || "●";
}

function punchLabel(punchType) {
    const map = {
        check_in: "IN", check_out: "OUT",
        break_out: "BRK OUT", break_in: "BRK IN",
        overtime_in: "OT IN", overtime_out: "OT OUT",
        leave: "LEAVE",
    };
    return map[punchType] || punchType;
}

function verificationClass(vtype) {
    const map = {
        fingerprint: "badge-fp", face: "badge-face", card: "badge-card",
        password: "badge-pw", rfid: "badge-rfid", palm: "badge-palm",
    };
    return "badge-verif " + (map[vtype] || "");
}

function syncClass(status) {
    const map = { synced: "dot-green", pending: "dot-yellow", failed: "dot-red", partial: "dot-orange" };
    return "sync-dot " + (map[status] || "dot-gray");
}

// ── Real-time event coalescing ──────────────────────────────────────────
// Bus events coalesce into ONE refresh set per window instead of three
// RPCs per event. The window is anchored at the FIRST event; later events
// inside the window are absorbed (their employee_ids accumulate). Refresh
// sets never stack in parallel: while one set is in flight the next fire
// re-checks every EVENT_REFRESH_RETRY_MS until the pool is free.
const EVENT_REFRESH_WINDOW_MS = 2000;   // absorb events 2 s from the first
const EVENT_REFRESH_RETRY_MS = 250;     // re-check while a set is in flight

// ═══════════════════════════════════════════════════════════════════════════
// SearchableSelect — autocomplete dropdown (unchanged)
// ═══════════════════════════════════════════════════════════════════════════
export class SearchableSelect extends Component {
    static template = "usl_attendances.SearchableSelect";
    static props = {
        options: { type: Array },
        value: { type: [Number, String, { value: null }], optional: true },
        placeholder: { type: String, optional: true },
        onChange: { type: Function, optional: true },
        disabled: { type: Boolean, optional: true },
    };

    setup() {
        this.inputRef = useRef("input");
        this.state = useState({ search: "", open: false, activeIndex: -1 });
    }

    get selectedName() {
        const opt = this.props.options.find((o) => (o.id ?? o.value) == this.props.value);
        return opt ? (opt.name || opt.label || "") : "";
    }

    get filteredOptions() {
        const q = this.state.search.toLowerCase().trim();
        if (!q) return this.props.options;
        return this.props.options.filter((o) => {
            const display = o.name || o.label || "";
            return display.toLowerCase().includes(q);
        });
    }

    get showDropdown() {
        return this.state.open && this.filteredOptions.length > 0;
    }

    onFocus() { this.state.open = true; this.state.search = this.selectedName; this.state.activeIndex = -1; }
    onInput(ev) { this.state.search = ev.target.value; this.state.open = true; this.state.activeIndex = -1; }
    onBlur() { setTimeout(() => { this.state.open = false; this.state.search = ""; }, 150); }
    selectOption(opt) { this.props.onChange(opt.id ?? opt.value); this.state.open = false; this.state.search = ""; this.state.activeIndex = -1; }
    clearSelection() { this.props.onChange(null); this.state.search = ""; this.state.open = false; }
    onKeydown(ev) {
        const opts = this.filteredOptions;
        if (!this.state.open || opts.length === 0) return;
        if (ev.key === "ArrowDown") { ev.preventDefault(); this.state.activeIndex = Math.min(this.state.activeIndex + 1, opts.length - 1); }
        else if (ev.key === "ArrowUp") { ev.preventDefault(); this.state.activeIndex = Math.max(this.state.activeIndex - 1, -1); }
        else if (ev.key === "Enter" && this.state.activeIndex >= 0) { ev.preventDefault(); this.selectOption(opts[this.state.activeIndex]); }
        else if (ev.key === "Escape") { this.state.open = false; this.state.search = ""; this.inputRef.el?.blur(); }
    }
}

// ═══════════════════════════════════════════════════════════════════════════
// DeviceStatusBar
// ═══════════════════════════════════════════════════════════════════════════
export class DeviceStatusBar extends Component {
    static template = "usl_attendances.DeviceStatusBar";
    static props = {};

    setup() {
        this.orm = useService("orm");
        this.state = useState({ devices: [], loading: true, total: 0, online: 0, offline: 0 });
        onWillStart(() => this._fetch());
    }

    async _fetch() {
        this.state.loading = true;
        try {
            const data = await this.orm.call("hr.attendance.dashboard", "get_device_status", []);
            if (data) {
                this.state.devices = data.devices || [];
                this.state.total = data.total_devices || 0;
                this.state.online = data.online_devices || 0;
                this.state.offline = data.offline_devices || 0;
            }
        } catch (e) { /* silent */ }
        this.state.loading = false;
    }

    formatTime(iso) { return formatRelativeTime(iso); }
}

// ═══════════════════════════════════════════════════════════════════════════
// DepartmentBreakdown
// ═══════════════════════════════════════════════════════════════════════════
export class DepartmentBreakdown extends Component {
    static template = "usl_attendances.DepartmentBreakdown";
    static props = { departments: { type: Array } };
}

// ═══════════════════════════════════════════════════════════════════════════
// ActivityFeed
// ═══════════════════════════════════════════════════════════════════════════
export class ActivityFeed extends Component {
    static template = "usl_attendances.ActivityFeed";
    static props = {
        records: { type: Array },
        onEmployeeClick: { type: Function, optional: true },
    };

    formatTime(iso) { return formatRelativeTime(iso); }
    pIcon(pt) { return punchIcon(pt); }
    pLabel(pt) { return punchLabel(pt); }
    vClass(vt) { return verificationClass(vt); }
    sClass(st) { return syncClass(st); }
}

// ═══════════════════════════════════════════════════════════════════════════
// CellDetailPopover
// ═══════════════════════════════════════════════════════════════════════════
export class CellDetailPopover extends Component {
    static template = "usl_attendances.CellDetailPopover";
    static props = {
        visible: { type: Boolean },
        employeeName: { type: String, optional: true },
        date: { type: String, optional: true },
        records: { type: Array },
        loading: { type: Boolean },
        position: { type: Object, optional: true },
        onClose: { type: Function },
    };

    formatTime(iso) { return formatRelativeTime(iso); }
    pIcon(pt) { return punchIcon(pt); }
    pLabel(pt) { return punchLabel(pt); }
    vClass(vt) { return verificationClass(vt); }
    sClass(st) { return syncClass(st); }
    get style() {
        const p = this.props.position || { x: 100, y: 100 };
        return `left:${Math.min(p.x, window.innerWidth - 380)}px;top:${Math.min(p.y, window.innerHeight - 360)}px`;
    }
}

// ═══════════════════════════════════════════════════════════════════════════
// EmployeeDetailModal
// ═══════════════════════════════════════════════════════════════════════════
export class EmployeeDetailModal extends Component {
    static template = "usl_attendances.EmployeeDetailModal";
    static props = {
        employeeId: { type: [Number, { value: null }], optional: true },
        visible: { type: Boolean },
        onClose: { type: Function },
        selfService: { type: Boolean, optional: true },
    };

    setup() {
        this.orm = useService("orm");
        this.state = useState({ employee: null, attendance: null, calendar: [], loading: false });
        this._requestId = 0;
        this._onKeydown = (ev) => { if (ev.key === "Escape") this.props.onClose(); };

        onWillStart(() => {
            document.addEventListener("keydown", this._onKeydown);
            // If the component mounts with a valid employeeId (e.g. initial
            // state already set), load immediately.  Otherwise wait for the
            // first onWillUpdateProps to deliver the real id.
            if (this.props.employeeId) {
                this._load(this.props.employeeId);
            }
        });

        onWillUpdateProps((nextProps) => {
            // When the employee id changes (including null → id), start a
            // fresh load.  We pass nextProps.employeeId explicitly because
            // during onWillUpdateProps `this.props` still holds the *old*
            // values — reading this.props.employeeId here would see stale
            // data and skip the load.
            if (nextProps.employeeId && nextProps.employeeId !== this.props.employeeId) {
                this._load(nextProps.employeeId);
            }
        });

        onWillUnmount(() => {
            document.removeEventListener("keydown", this._onKeydown);
        });
    }

    // ── Internal ───────────────────────────────────────────────────────

    async _load(employeeId) {
        // Use the explicit argument when called from onWillUpdateProps
        // (where this.props is stale), otherwise fall back to current props.
        const empId = employeeId ?? this.props.employeeId;
        if (!empId) return;

        // Sequence counter so that when the user rapidly clicks different
        // employees only the *most recent* request's result is applied.
        const requestId = ++this._requestId;

        this.state.loading = true;
        this.state.employee = null;
        this.state.attendance = null;
        this.state.calendar = [];

        try {
            const data = await this.orm.call(
                "hr.attendance.dashboard", "get_employee_detail",
                [empId],
                // Self-service mode: the server scopes the call to the
                // logged-in user's own employee and rejects any other id.
                { self_service: this.props.selfService || null },
            );
            // Discard if a newer request was started while this one was in flight.
            if (this._requestId !== requestId) return;

            if (data) {
                this.state.employee = data.employee || null;
                this.state.attendance = data.attendance || null;
                this.state.calendar = data.calendar || [];
            }
        } catch (_e) {
            if (this._requestId === requestId) {
                this.state.employee = null;
                this.state.attendance = null;
                this.state.calendar = [];
            }
        } finally {
            if (this._requestId === requestId) {
                this.state.loading = false;
            }
        }
    }

    get statusClass() { return (s) => ({ present: "mc-present", absent: "mc-absent", late: "mc-late", leave: "mc-leave", weekend: "mc-weekend", holiday: "mc-holiday", half_day: "mc-halfday", early_out: "mc-earlyout", late_early: "mc-lateearly", missing_checkout: "mc-missing", future: "mc-future" }[s] || ""); }
    get statusLabel() { return (s) => ({ present: "P", absent: "A", late: "L!", leave: "Lv", weekend: "W", holiday: "H", half_day: "HD", early_out: "E", late_early: "LE", missing_checkout: "MC", future: "" }[s] || ""); }
    formatHours(h) { if (!h) return "0h"; const hrs = Math.floor(h); const mins = Math.round((h - hrs) * 60); return hrs ? `${hrs}h ${mins}m` : `${mins}m`; }
}

// ═══════════════════════════════════════════════════════════════════════════
// TestingPanel
// ═══════════════════════════════════════════════════════════════════════════
export class TestingPanel extends Component {
    static template = "usl_attendances.TestingPanel";
    static props = {
        onDataChanged: { type: Function },
        employees: { type: Array },
    };

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        const today = new Date().toISOString().slice(0, 10);
        this.state = useState({
            // Scenario form
            scenario: "normal_day",
            scenarioEmpId: 1,
            scenarioDate: today,
            scenarioRunning: false,
            scenarioResult: null,
            // Mock data form
            mockStartDate: today,
            mockNumDays: 30,
            mockMode: "all",
            mockFilterValue: "",
            mockBreaks: true,
            mockOvertime: true,
            mockSeed: "",
            mockRunning: false,
            mockResult: null,
            resetRunning: false,
        });
        this.scenarios = [
            "normal_day", "late_entry", "absent", "only_check_in",
            "multiple_check_in", "early_out", "overtime", "weekend_work",
            "holiday_work", "missing_checkout", "duplicate_punch", "night_shift",
            "half_day", "device_offline",
        ];
    }

    async _runScenario() {
        this.state.scenarioRunning = true;
        this.state.scenarioResult = null;
        try {
            const r = await this.orm.call("hr.attendance.dashboard", "trigger_test_scenario", [
                this.state.scenario, this.state.scenarioEmpId, this.state.scenarioDate,
            ]);
            this.state.scenarioResult = r;
            if (r && r.records_generated !== undefined) {
                this.notification.add(`Scenario "${this.state.scenario}" generated: ${r.records_generated} records`, { type: "success" });
            }
            this.props.onDataChanged();
        } catch (e) {
            this.state.scenarioResult = { message: e.message };
            this.notification.add("Scenario failed: " + e.message, { type: "danger" });
        }
        this.state.scenarioRunning = false;
    }

    async _runMockData() {
        this.state.mockRunning = true;
        this.state.mockResult = null;
        try {
            const params = {
                start_date: this.state.mockStartDate,
                num_days: this.state.mockNumDays,
                include_breaks: this.state.mockBreaks,
                include_overtime: this.state.mockOvertime,
            };
            if (this.state.mockSeed) params.seed = parseInt(this.state.mockSeed);
            if (this.state.mockMode === "department" && this.state.mockFilterValue) params.department = this.state.mockFilterValue;
            else if (this.state.mockMode === "role" && this.state.mockFilterValue) params.role = this.state.mockFilterValue;
            else if (this.state.mockMode === "specific" && this.state.mockFilterValue) params.employee_ids = this.state.mockFilterValue;

            const r = await this.orm.call("hr.attendance.dashboard", "generate_mock_records", [], params);
            this.state.mockResult = r;
            if (r && r.new_records !== undefined) {
                this.notification.add(`Generated ${r.new_records} mock records for ${r.employees_count || "?"} employees`, { type: "success" });
            }
            this.props.onDataChanged();
        } catch (e) {
            this.state.mockResult = { message: e.message };
            this.notification.add("Generation failed: " + e.message, { type: "danger" });
        }
        this.state.mockRunning = false;
    }

    async _resetAll() {
        if (!confirm("Delete ALL mock attendance data? This cannot be undone.")) return;
        this.state.resetRunning = true;
        try {
            const r = await this.orm.call("hr.attendance.dashboard", "reset_mock_records", []);
            this.notification.add(r.message || "All mock data cleared", { type: "warning" });
            this.props.onDataChanged();
        } catch (e) {
            this.notification.add("Reset failed: " + e.message, { type: "danger" });
        }
        this.state.resetRunning = false;
    }
}

// ═══════════════════════════════════════════════════════════════════════════
// AttendanceDashboard (enhanced)
// ═══════════════════════════════════════════════════════════════════════════
export class AttendanceDashboard extends Component {
    static template = "usl_attendances.AttendanceDashboard";
    static components = { SearchableSelect, DeviceStatusBar, DepartmentBreakdown, ActivityFeed, CellDetailPopover, EmployeeDetailModal, TestingPanel };
    // No static props — Owl won't validate, so framework props pass through.
    // selfService is extracted from the action context in extractProps().
    static displayName = "Attendance Dashboard";

    static extractProps(action) {
        const ctx = action.context || {};
        return { selfService: ctx.self_service === true };
    }

    setup() {
        this.orm = useService("orm");
        this.actionService = useService("action");
        this.notification = useService("notification");
        this.busService = useService("bus_service");
        this.selfService = this.props.selfService || false;

        this._lastUpdateTimestamp = null;
        this._pollInterval = null;
        this._pollCount = 0;
        this._busSubscribed = false;
        this._eventTimer = null;                    // coalesced-refresh setTimeout handle
        this._pendingEventEmployeeIds = new Set();  // employee ids absorbed since last fire
        this._eventRefreshInFlight = false;         // single-flight guard for refresh sets

        this.state = useState({
            loading: true,
            error: null,
            period: "this_month",
            department_id: null,
            employee_id: null,
            // Explicitly resolved viewer employee (server-authoritative).
            // The self-service view anchors to THIS — never to the first
            // row of a returned matrix.  null ⇒ no employee linked to the
            // logged-in user ⇒ controlled empty state.
            currentEmployee: null,
            noEmployee: false,
            job_position_id: null,
            job_title: null,
            status: null,
            punch_type: null,
            device_id: null,
            month: new Date().getMonth() + 1,
            year: new Date().getFullYear(),
            kpi: {},
            matrix: { dates: [], employees: [], month_label: "" },
            filters: {},
            department_summary: [],
            recent_records: [],
            // Calendar daily detail sidebar (self-service)
            calendarDate: "",
            calendarRecords: [],
            calendarLoading: false,
            // Popover state
            popover: { visible: false, employeeId: null, employeeName: "", date: "", records: [], loading: false, x: 0, y: 0 },
            // Modal state
            modalEmployeeId: null,
            modalVisible: false,
            // Testing panel
            testingOpen: false,
        });

        onWillStart(async () => {
            await this._fetchData();
            this._initRealtime();
        });

        onWillUnmount(() => {
            this._cleanupRealtime();
        });
    }

    // ── Real-time updates (Odoo bus + polling fallback) ────────────────

    _initRealtime() {
        this._subscribeToBus();
        // Fallback: if the bus worker hasn't started within 8 s,
        // activate Redis-based polling at a 30 s interval.
        this._fallbackTimer = setTimeout(() => {
            if (!this._busSubscribed) {
                this._startPolling();
            }
        }, 8000);
    }

    _cleanupRealtime() {
        if (this._fallbackTimer) {
            clearTimeout(this._fallbackTimer);
            this._fallbackTimer = null;
        }
        if (this._eventTimer) {
            clearTimeout(this._eventTimer);
            this._eventTimer = null;
        }
        this._pendingEventEmployeeIds.clear();
        this._unsubscribeFromBus();
        this._stopPolling();
    }

    // ── Odoo bus (primary — true push via WebSocket) ─────────────────

    async _subscribeToBus() {
        try {
            await this.busService.addChannel("attendance");
            this._busCallback = (payload) => {
                this._onAttendanceEvent(payload);
            };
            this.busService.subscribe("attendance_changed", this._busCallback);
            this._busSubscribed = true;
        } catch (_e) {
            // Bus unavailable — the fallback timer will start polling.
        }
    }

    _unsubscribeFromBus() {
        if (!this._busSubscribed) return;
        try {
            this.busService.unsubscribe("attendance_changed", this._busCallback);
        } catch (_e) { /* silent */ }
        try {
            this.busService.deleteChannel("attendance");
        } catch (_e) { /* silent */ }
        this._busSubscribed = false;
        this._busCallback = null;
    }

    _onAttendanceEvent(payload) {
        // In self-service mode, only react to own attendance events.
        const empId = payload.employee_id;
        if (this.selfService && this.state.employee_id && empId !== this.state.employee_id) {
            return;
        }
        // Coalesce: record the affected employee; the RPCs fire once, after
        // the window closes (see _scheduleEventRefresh / _fireEventRefresh).
        if (empId) {
            this._pendingEventEmployeeIds.add(empId);
        }
        this._scheduleEventRefresh();
    }

    _scheduleEventRefresh() {
        if (this._eventTimer !== null) {
            // Window already open (or a fire is retrying while a set is in
            // flight) — this event is absorbed into it. Nothing to do.
            return;
        }
        // First event of a quiet period: open a fresh window. The window is
        // fixed at EVENT_REFRESH_WINDOW_MS from THIS event and is never
        // extended by later events (bounded staleness by construction).
        this._eventTimer = setTimeout(
            () => this._fireEventRefresh(), EVENT_REFRESH_WINDOW_MS);
    }

    async _fireEventRefresh() {
        this._eventTimer = null;
        if (this._eventRefreshInFlight) {
            // Previous coalesced set still running (server busy). Keep the
            // pending employee set intact; retry shortly. Single-flight: we
            // never stack a second set on top of an in-flight one.
            this._eventTimer = setTimeout(
                () => this._fireEventRefresh(), EVENT_REFRESH_RETRY_MS);
            return;
        }
        // Snapshot AND clear: events arriving while these RPCs run open a
        // fresh window instead of being lost.
        const employeeIds = [...this._pendingEventEmployeeIds];
        this._pendingEventEmployeeIds.clear();

        this._eventRefreshInFlight = true;
        try {
            await Promise.allSettled([
                this._refreshKPI(),
                ...employeeIds.map((id) => this._refreshEmployeeRow(id)),
                this._refreshRecentActivity(),
            ]);
        } finally {
            this._eventRefreshInFlight = false;
        }
    }

    async _refreshKPI() {
        try {
            const result = await this.orm.call(
                "hr.attendance.dashboard", "get_kpi_summary", [], {
                    period: this.state.period,
                    department_id: this.state.department_id || null,
                    employee_id: this.state.employee_id || null,
                    job_position_id: this.state.job_position_id || null,
                    job_title: this.state.job_title || null,
                    status: this.state.status || null,
                    punch_type: this.state.punch_type || null,
                    device_id: this.state.device_id || null,
                    month: parseInt(this.state.month),
                    year: parseInt(this.state.year),
                    self_service: this.selfService || null,
                });
            if (result && result.kpi) {
                Object.assign(this.state.kpi, result.kpi);
            }
        } catch (_e) { /* silent */ }
    }

    async _refreshEmployeeRow(employeeId) {
        try {
            const result = await this.orm.call(
                "hr.attendance.dashboard", "get_employee_status",
                [employeeId],
                {
                    month: parseInt(this.state.month),
                    year: parseInt(this.state.year),
                    self_service: this.selfService || null,
                }
            );
            if (result && result.employee) {
                const employees = this.state.matrix.employees;
                const idx = employees.findIndex(e => e.id === result.employee.id);
                const newEmployees = [...employees];
                if (idx >= 0) {
                    newEmployees[idx] = result.employee;
                } else {
                    newEmployees.push(result.employee);
                }
                this.state.matrix = { ...this.state.matrix, employees: newEmployees };
            }
        } catch (_e) { /* silent */ }
    }

    async _refreshRecentActivity() {
        try {
            const records = await this.orm.call(
                "hr.attendance.dashboard", "get_recent_activity", [20],
                { self_service: this.selfService || null },
            );
            if (Array.isArray(records)) {
                this.state.recent_records = records;
            }
        } catch (_e) { /* silent */ }
    }

    // ── Polling fallback (when Odoo bus is unavailable) ────────────────

    _startPolling() {
        this._stopPolling();
        this._pollInterval = setInterval(() => this._checkForUpdates(), 30000);
    }

    _stopPolling() {
        if (this._pollInterval) {
            clearInterval(this._pollInterval);
            this._pollInterval = null;
        }
    }

    async _checkForUpdates() {
        try {
            const result = await this.orm.call(
                "hr.attendance.dashboard", "check_for_updates",
                [this._lastUpdateTimestamp],
            );
            if (!result) return;
            if (result.has_updates === null) {
                // Redis unavailable too — periodic full refresh every 120 s
                this._pollCount++;
                if (this._pollCount % 4 === 0) {
                    await this._fetchData();
                }
                return;
            }
            if (result.has_updates && this._lastUpdateTimestamp) {
                this._lastUpdateTimestamp = result.latest_timestamp;
                await this._fetchData();
            } else if (result.has_updates && !this._lastUpdateTimestamp) {
                this._lastUpdateTimestamp = result.latest_timestamp;
            }
        } catch (_e) { /* silent */ }
    }

    // ── Data ───────────────────────────────────────────────────────────────

    async _fetchData() {
        this.state.loading = true;
        this.state.error = null;
        try {
            const data = await this.orm.call("hr.attendance.dashboard", "get_dashboard_data", [], {
                period: this.state.period,
                department_id: this.state.department_id || null,
                employee_id: this.state.employee_id || null,
                job_position_id: this.state.job_position_id || null,
                job_title: this.state.job_title || null,
                status: this.state.status || null,
                punch_type: this.state.punch_type || null,
                device_id: this.state.device_id || null,
                month: parseInt(this.state.month),
                year: parseInt(this.state.year),
                // Marks a "My Attendance" request: the server scopes the
                // response to the logged-in user's own employee (even for
                // HR users) and ignores the employee_id above.
                self_service: this.selfService || null,
            });
            this.state.kpi = data.kpi || {};
            this.state.matrix = data.matrix || { dates: [], employees: [], month_label: "" };
            this.state.filters = data.filters || {};
            this.state.department_summary = data.department_summary || [];
            this.state.recent_records = data.recent_records || [];
            if (this.selfService) {
                // Server-authoritative viewer resolution: never guess from
                // the first matrix row.
                const viewer = data.current_employee || null;
                this.state.currentEmployee = viewer;
                this.state.employee_id = viewer ? viewer.id : null;
                this.state.noEmployee = !viewer;
            } else if (this._reconcileFilterSelections()) {
                // A parent filter change invalidated a child selection and
                // the server's narrowed option lists confirmed it — refetch
                // once without the stale value so the data on screen always
                // matches the filters shown.
                this.state.loading = false;
                return this._fetchData();
            }
            this.state.loading = false;
        } catch (err) {
            this.state.error = err.message || "Failed to load dashboard data";
            this.state.loading = false;
        }
    }

    // ── Period & filter handlers ───────────────────────────────────────────

    onPeriodClick(period) { this.state.period = period; this._fetchData(); }

    onFilterChanged(field, value) {
        this.state[field] = value;
        this._fetchData();
    }

    // ── Organisational filters — cascading Department → Job Position →
    //    Job Title → Employee.  The server already returns mutually
    //    narrowed option lists; here a parent change immediately drops
    //    child selections that are no longer valid, so no stale filter
    //    value survives.  The backend applies every remaining filter as
    //    a plain AND regardless — this is UX polish, not correctness.
    onOrgFilterChanged(field, value) {
        this.state[field] = value;
        this._pruneChildFilters(field);
        this._fetchData();
    }

    _pruneChildFilters(parentField) {
        const cascade = [
            ["department_id", null],
            ["job_position_id", "job_positions"],
            ["job_title", "job_titles"],
            ["employee_id", "employees"],
        ];
        const start = cascade.findIndex(([f]) => f === parentField);
        if (start < 0) return false;
        let changed = false;
        for (const [field, optionsKey] of cascade.slice(start + 1)) {
            const current = this.state[field];
            if (current == null) continue;
            const options = (optionsKey && this.state.filters[optionsKey]) || [];
            const stillValid = options.some((o) => (o.id ?? o.value) == current);
            if (!stillValid) { this.state[field] = null; changed = true; }
        }
        return changed;
    }

    // After a fetch the server's freshly narrowed option lists are
    // authoritative — re-validate every cascading selection against them.
    // Returns true when a selection was dropped (the caller refetches so
    // the dashboard never rests on a result computed with a stale filter).
    _reconcileFilterSelections() {
        let changed = false;
        for (const field of ["department_id", "job_position_id", "job_title", "employee_id"]) {
            if (this._pruneChildFilters(field)) changed = true;
        }
        return changed;
    }

    // ── Matrix cell click → popover ────────────────────────────────────────

    async onCellClick(employeeId, employeeName, date, ev) {
        const rect = ev.target.getBoundingClientRect();
        this.state.popover = {
            visible: true, employeeId, employeeName, date,
            records: [], loading: true,
            x: rect.left + rect.width / 2,
            y: rect.bottom + 8,
        };
        try {
            const records = await this.orm.call(
                "hr.attendance.dashboard", "get_cell_detail",
                [employeeId, date],
                { self_service: this.selfService || null },
            );
            this.state.popover.records = records || [];
        } catch (e) { /* silent */ }
        this.state.popover.loading = false;
    }

    closePopover() {
        this.state.popover = { ...this.state.popover, visible: false };
    }

    // ── Calendar day click → show punches in sidebar (self-service) ─────

    async onCalendarDayClick(dateStr) {
        this.state.calendarDate = dateStr;
        this.state.calendarRecords = [];
        this.state.calendarLoading = true;
        try {
            const empId = this.state.employee_id;
            const records = await this.orm.call(
                "hr.attendance.dashboard", "get_cell_detail",
                [empId, dateStr],
                { self_service: this.selfService || null },
            );
            this.state.calendarRecords = records || [];
        } catch (e) { /* silent */ }
        this.state.calendarLoading = false;
    }

    // ── Employee click → modal ─────────────────────────────────────────────

    onEmployeeClick(employeeId) {
        console.log("[Dashboard] onEmployeeClick() — employeeId =", employeeId, "type =", typeof employeeId);
        this.state.modalEmployeeId = employeeId;
        this.state.modalVisible = true;
        console.log("[Dashboard] onEmployeeClick() — state.modalEmployeeId =", this.state.modalEmployeeId, "state.modalVisible =", this.state.modalVisible);
    }

    closeModal() {
        console.log("[Dashboard] closeModal()");
        this.state.modalVisible = false;
        this.state.modalEmployeeId = null;
    }

    // ── Formatting ─────────────────────────────────────────────────────────

    // ── Computed employee stats for self-service card ────────────────────

    // The viewer's OWN matrix row — matched against the server-resolved
    // current employee id.  NEVER falls back to the first row of the
    // returned list: if the viewer's row is absent, there is nothing to
    // show (the noEmployee / empty-data state handles that).
    get myRow() {
        const viewerId = this.state.currentEmployee?.id;
        if (!viewerId) return null;
        return this.state.matrix.employees?.find(e => e.id === viewerId) || null;
    }

    get employeeCardStats() {
        const emp = this.myRow;
        if (!emp) return null;
        const today = new Date().getDate();
        const todayStatus = emp.daily_status?.[today];
        const statusLabel = todayStatus?.status || "unknown";
        const todayHours = todayStatus?.hours || 0;

        // Count late/early days from daily_status (engine-computed).
        let lateDays = 0;
        let earlyOutDays = 0;
        let totalOvertime = 0;
        if (emp.daily_status) {
            for (const key of Object.keys(emp.daily_status)) {
                const s = emp.daily_status[key]?.status || "";
                if (s === "late" || s === "late_early") lateDays++;
                if (s === "early_out" || s === "late_early") earlyOutDays++;
                totalOvertime += (emp.daily_status[key]?.overtime || 0);
            }
        }

        // Overtime = sum of per-day engine-computed overtime from the backend.
        const overtime = Math.round(totalOvertime * 10) / 10;

        return {
            todayStatus: statusLabel,
            todayLeaveName: todayStatus?.leave_name || "",
            todayHours: todayHours,
            lateDays: lateDays,
            earlyOutDays: earlyOutDays,
            overtime: overtime,
            employeeId: this.state.employee_id || emp.id || 0,
        };
    }

    formatHours(h) {
        if (!h) return "0h";
        const hrs = Math.floor(h);
        const mins = Math.round((h - hrs) * 60);
        return hrs ? `${hrs}h ${mins}m` : `${mins}m`;
    }

    formatOvertime(o) {
        if (!o || o <= 0) return "";
        if (o >= 1) {
            return parseFloat(o.toFixed(1)) + "h";
        }
        return Math.round(o * 60) + "min";
    }

    // ── Computed daily detail summary for selected calendar date ───────
    get dailyDetailSummary() {
        const records = this.state.calendarRecords || [];
        if (!records.length) return null;

        const checkIns = records.filter(r => r.punch_type === 'check_in');
        const checkOuts = records.filter(r => r.punch_type === 'check_out');
        const firstIn = checkIns.length ? checkIns[0].time : null;
        const lastOut = checkOuts.length ? checkOuts[checkOuts.length - 1].time : null;

        // Look up engine-computed values from the matrix for this day.
        const dateStr = this.state.calendarDate;
        let engineHours = 0;
        let engineOvertime = 0;
        let engineStatus = 'unknown';
        const emp = this.myRow;
        if (emp && dateStr) {
            const dayNum = new Date(dateStr + 'T00:00:00').getDate();
            const dayStatus = emp.daily_status?.[dayNum];
            if (dayStatus) {
                engineHours = dayStatus.hours || 0;
                engineOvertime = dayStatus.overtime || 0;
                engineStatus = dayStatus.status || 'unknown';
            }
        }

        // All duration/status values come from the backend engine.
        // JS does NO independent time calculations.
        return {
            firstCheckIn: formatTime12h(firstIn),
            lastCheckOut: formatTime12h(lastOut),
            totalHours: engineHours,
            lateMinutes: 0,       // engine computes this; read from status
            overtime: engineOvertime,
            status: engineStatus,
            punchCount: records.length,
        };
    }

    // ── Calendar grid alignment: pad cells so dates align with weekdays ──
    // Week starts Sunday → Sun=0, Mon=1, …, Sat=6
    get calendarPadCells() {
        const dates = this.state.matrix.dates;
        if (!dates || !dates.length) return [];
        const offsetMap = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
        const offset = offsetMap[dates[0].weekday] || 0;
        return Array.from({ length: offset }, (_, i) => i);
    }

    get periodLabel() {
        const map = {
            today: "Today", yesterday: "Yesterday",
            this_week: "This Week", this_month: "This Month",
            last_7_days: "Last 7 Days", last_30_days: "Last 30 Days",
        };
        return map[this.state.period] || "Today";
    }

    statusClass(status) {
        const map = {
            present: "matrix-cell--present", absent: "matrix-cell--absent",
            leave: "matrix-cell--leave", weekend: "matrix-cell--weekend",
            holiday: "matrix-cell--holiday", late: "matrix-cell--late",
            future: "matrix-cell--future", early_out: "matrix-cell--early-out",
            half_day: "matrix-cell--half-day", late_early: "matrix-cell--late-early",
            missing_checkout: "matrix-cell--missing-checkout",
        };
        return map[status] || "";
    }

    statusLabel(status) {
        const map = {
            present: "P", absent: "A", leave: "L",
            weekend: "W", holiday: "H", late: "L!",
            early_out: "E", half_day: "HD", late_early: "LE",
            missing_checkout: "MC",
        };
        return map[status] || "";
    }

    // Per-cell label: a leave cell shows its Time Off Type code (e.g. SL)
    // instead of the generic "L" — the code rides on the cell payload from
    // the backend (hr.leave.type.code), so new Time Off Types appear with
    // no front-end change.  Falls back to the generic label for types
    // without a code and for every non-leave status.
    cellLabel(cell) {
        if (!cell) return "";
        if (cell.status === "leave" && cell.leave_code) return cell.leave_code;
        return this.statusLabel(cell.status);
    }

    // Full human-readable cell text (tooltip).  A leave cell names its
    // Time Off Type ("On Leave — Sick Leave (USL)").
    cellTitle(cell) {
        if (!cell) return "";
        if (cell.status === "leave") {
            return cell.leave_name ? "On Leave — " + cell.leave_name : "On Leave";
        }
        const names = {
            present: "Present", absent: "Absent", late: "Late",
            late_early: "Late + Early Out", early_out: "Early Out",
            weekend: "Weekend", holiday: "Holiday",
            missing_checkout: "Missing Checkout", future: "Upcoming",
        };
        return names[cell.status] || "";
    }

    // Calendar cell tooltip: the date plus the cell's status/type text.
    calendarDayTitle(dateStr, cell) {
        const title = this.cellTitle(cell);
        return title ? `${dateStr} — ${title}` : dateStr;
    }

    verificationClass(vtype) {
        const map = {
            fingerprint: "badge-verif badge-fp", face: "badge-verif badge-face",
            card: "badge-verif badge-card", password: "badge-verif badge-pw",
            rfid: "badge-verif badge-rfid", palm: "badge-verif badge-palm",
        };
        return map[vtype] || "badge-verif";
    }

    // ── Navigation ─────────────────────────────────────────────────────────

    openAttendanceList() {
        this.actionService.doAction("hr_attendance.hr_attendance_action");
    }

    // Monthly Late/Absent PDF report wizard, pre-filled with the month
    // currently shown on the dashboard.
    openReportWizard() {
        this.actionService.doAction(
            "usl_attendances.action_attendance_report_wizard", {
                additionalContext: {
                    default_month: String(parseInt(this.state.month, 10)),
                    default_year: parseInt(this.state.year, 10),
                },
            });
    }

    toggleTesting() {
        this.state.testingOpen = !this.state.testingOpen;
    }
}

registry.category("actions").add("usl_attendance_dashboard", AttendanceDashboard);
