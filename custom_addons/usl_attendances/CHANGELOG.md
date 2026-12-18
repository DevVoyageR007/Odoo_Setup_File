# Changelog — usl_attendances

## [19.0.1.12.0] — 2026-09-09

### Performance — dashboard real-time refresh coalescing

Bus events (attendance punches) previously triggered THREE RPCs per event
(`get_kpi_summary`, `get_employee_status`, `get_recent_activity`) with no
debounce; ingest bursts multiplied this across every open tab (~24% of all
production traffic per the Phase-1 analysis).

- `_onAttendanceEvent` now records the affected employee id and schedules
  ONE coalesced refresh set per 2-second fixed window (`EVENT_REFRESH_WINDOW_MS`):
  KPI once, one row per distinct affected employee, activity once.
- The window is anchored at the first event and never extended — under a
  continuous morning rush the dashboard still refreshes at least every 2 s.
- Single-flight guard: while a refresh set is in flight the next fire
  retries every 250 ms instead of stacking parallel RPC sets.
- Events arriving while RPCs run open a fresh window (never dropped).
- `_cleanupRealtime` clears the pending timer and set on unmount.
- Unchanged by design: bus subscription, the 8 s fallback timer, the 30 s
  Redis polling fallback, `check_for_updates`, full `_fetchData` reloads,
  and every filter handler. Pure client-side arrival-rate fix.

### Reliability — WebSocket heartbeat moved out of the ingest transaction

Every WebSocket frame used to write the `usl_websocket.last_message_at`
telemetry parameter **inside** the ingest transaction.  The publisher
broadcasts each frame to every connected client thread at once, so those
writes collided on one `ir_config_parameter` row; under REPEATABLE READ
the loser's whole transaction — ingested events and reconciliation
included — aborted with a `SerializationFailure` and a full traceback
(~69k "ingest failed" tracebacks in the log history).

- `_ingest` now commits only the replay / device-log / reconciliation
  work; the timestamp moved to `_touch_heartbeat`, its own short
  transaction that catches-and-drops on contention (another worker's
  fresher write lands within seconds — the value is display-only
  telemetry; nothing consumes it for logic, the replay cursor stays
  `MAX(event_id)` over `attendance_device_log`).
- The heartbeat is throttled to one write per 30 s per process
  (`_HEARTBEAT_MIN_INTERVAL`; `0.0` restores per-message writes with the
  same isolation).  A failed ingest never refreshes it, matching the old
  rollback semantics.
- `_set_status` contention at connect/disconnect bursts now logs at
  DEBUG instead of a traceback.  Status values, keys and triggers are
  unchanged.

## [19.0.1.11.0] — 2026-09-08

### Added — monthly Late / Absent attendance report (PDF)

A printable monthly report reproducing the legacy "Salary Deduction Due
to Delay" PDF design (same renderer family: QWeb → wkhtmltopdf, Lato
typography, #CCCCCC header / #E6E1E1 department bands / #DEE2E6 borders),
minus the Branch field and the Deduction Amount column:

- **New wizard** `usl.attendance.report.wizard` (TransientModel): month,
  year, report type (Late only / Absent only / Late & Absent) and a
  "late days more than N" threshold that filters ONLY the Late section
  (the Absent section always shows actual counts).
- **Both mode** renders two separate documents in one PDF (page-break),
  with a shared footer (black rule, print datetime, company website,
  Page x / y).
- **Data rules mirror the Attendance Dashboard cells exactly** — no new
  attendance math: a late day is a working day with an attendance record
  whose engine status is `late`/`late_early` and no validated Time Off;
  an absent day is a past working day with NO record, NO validated Time
  Off (Sick / Casual / any approved leave) and NO public holiday (the
  dashboard's "A" cells).  Computation reuses the engine
  (`_utc_to_local`) and the dashboard helpers (`_is_non_working_day`,
  `_get_public_holiday_dates`).
- **Job Type** column reads Employee → Payroll → Contract Type
  (`contract_type_id`); **Emp Code** is the device barcode (dashboard
  fallback `EMP-xxx`).
- Rows grouped by Department (ordered by lowest employee code, rows by
  code) with a bold Total row of day counts.
- **Scoped to the active company** — whichever company the report is
  generated from, only that company's data is shown; the company
  letterhead and footer website come from the company record
  (Settings → Companies → website; blank if unset).
- **Entry points**: a "Download Report" button on the Attendance
  Dashboard header (pre-fills the wizard with the displayed month/year)
  and a Late / Absent Report item in the Attendance app's existing
  Reporting menu (next to Attendances and Time Off Ledger; Attendance
  Officer group).
- The print action carries NO data payload — the web client's report
  URL builder only puts the record ids in the download URL when
  `action.data` is empty; with a payload it sends `?options=...` and
  the render route receives no docids.
- Rendering-context model `report.usl_attendances.report_attendance_late_absent`
  (AbstractModel) re-derives the payload from the wizard record — the
  `/report/pdf/<name>/<docids>` download route renders with an empty
  `data` dict, so wizard reports must self-serve their values.
- The print action bypasses the external document-layout configurator
  (`config=False`) — the report carries its own letterhead, so users of
  companies without an `external_report_layout_id` get the PDF directly.
- Only the selected mode's section is computed (a late-only report
  skips the per-day absent sweep); the skipped section ships as an
  empty structure so the payload shape stays constant.

## [19.0.1.10.0] — 2026-09-01

### Added — leave cells show their Time Off Type (dynamic)

Display-layer only — no DB change, no engine/settlement change.  A
validated leave day now shows WHICH type it is, read live from
``hr.leave.type`` (Time Off → Configuration → Time Off Types), so a newly
configured type appears on the dashboard automatically:

- Matrix cell label: the type's short code (e.g. ``SL``) instead of the
  generic ``Lv``; types without a code fall back to ``Lv``.
- Tooltip / self-service badge / "My Attendance" calendar: the type name
  (e.g. "On Leave — Sick Leave (USL)").
- Day-detail popover: a synthetic 🌴 LEAVE row names the type and the
  approved span.
- The cell ``status`` stays the generic ``leave`` — colours, the On Leave
  KPI and the status filter are untouched.

## [19.0.1.9.0] — 2026-09-01

### Changed — removed the half_day classification and the break derivation

Code-level removal only — NO database change (no field/column removal, no
data migration).  Existing records keep their stored `half_day` status and
`break_minutes`; new records follow the rules below.

- **half_day removed** (`attendance.calculation.engine._derive_status`): a
  closed day worked less than half the scheduled span is no longer
  classified `half_day` — it derives its normal status (`early_out` /
  `late_early` / etc.).  `compute_summary` no longer returns a `half_days`
  counter.  The status is no longer offered in the dashboard's status
  filter, but historical rows that store it still render as Half Day
  (display mappings kept).
- **Break derivation removed** (`attendance.sync.service`):
  `_compute_break_minutes` (typed `break_out`→`break_in` pairing) and
  `_derive_untyped_break_minutes` (intermediate-punch heuristic) deleted;
  `_derive_day_structure` always returns `break_minutes = 0`; intermediate
  punches keep their raw `punch_type` in `_classify_day_punches` (no more
  `break_out`/`break_in` role pairing); settlement no longer writes
  `break_minutes`.
- **Kept for stability**: the `break_minutes` field and the engine's
  subtraction (legacy records recompute identically), every call signature
  (incl. the 3-tuple `_derive_day_structure` return and
  `_settle_employee_day`'s `break_minutes` parameter), and the JS/XML
  display mappings for historical values.

## [19.0.1.0.5] — 2026-08-13

### Fixed — `KeyError: 'usl.zkteco.config'` in dashboard RPC

`hr.attendance.dashboard.get_device_status()` was calling
`self.env["usl.zkteco.config"].sudo().search(...)` unconditionally.  That
model lives in `usl_hr_payroll`; when the module isn't installed (e.g. in a
WebSocket-only deployment) the RPC crashed with `KeyError`.  The other
device-log model (`attendance.device.log`) was already guarded in the same
file via the `hr.leave` pattern.

Wrapped the device-config / device-log block in the same
`if "model.name" in self.env:` guard.  Behaviour when the models are absent:
fall through to the API client, then to an empty payload.  When
`usl_hr_payroll` is installed, behaviour is unchanged.

## [19.0.1.0.4] — 2026-08-13

### Changed — WebSocket-only deployment support

- Removed `data/middleware_sync_cron.xml` from the manifest's `data=` list so
  fresh installs don't create the `cron_middleware_sync` record.  The cron
  was the source of `KeyError: 'attendance.device.log'` in WebSocket-only
  deployments where `usl_hr_payroll` (which provides that model) is not
  installed.
- `UslMiddlewareSyncService.sync_now()` and `get_sync_status()` now guard
  with `if "attendance.device.log" not in self.env:` and return a friendly
  no-op success / zeroed counts respectively.  Matches the existing
  pattern used in `hr.attendance.dashboard`.  This means the UI "Sync Now"
  button and any re-enabled cron degrade gracefully instead of crashing.

### Operations

- The previously-installed cron record
  (`usl_attendances.cron_middleware_sync_ir_actions_server`) was flipped to
  `active=false` in the live DB.  If you ever install `usl_hr_payroll` and
  want the REST middleware path back, set the cron to active again (no
  code change needed — `sync_now()` will start working).

## [19.0.1.0.3] — 2026-08-13

### Changed — WebSocket ingestion aligned with `zkteco_api/publisher.py`

- Snapshot datetime strings are now parsed as **tz-aware ISO with offset**
  (the publisher runs `(... AT TIME ZONE 'Asia/Dhaka')` and emits
  `.isoformat()` results). Naive strings still work (assumed source TZ).
- The message handler no longer branches on `type` or filters by `trigger`.
  Both `snapshot` and `update` frames carry the **full recomputed snapshot**,
  which is ingested entry-by-entry.
- `_upsert_snapshot_entry` now tolerates a row where `first_entry_bd` is
  `null` and only `last_entry_bd` is set (the publisher's pre-06:00-BD-only
  case). The late punch is recorded as an **open attendance** with only
  `check_out` populated; `check_in` stays empty.
- A row with both fields null is skipped (defensive — the publisher's SQL
  already filters by today's date, but a malformed frame must not crash).
- Settings form help text updated to reflect the publisher's
  `WS_AUTH_TOKEN` constant-time check and bind defaults.

### Removed — dead code paths
- `_trigger_to_utc` (only used by the deleted trigger-punch fallback).
- `_upsert_trigger_punch` (publisher always delivers the full snapshot;
  per-punch reconstruction is not needed and was misaligned with the
  day-based idempotent upsert in `hr.attendance.create`).
- `first_entry` / `last_entry` (non-`_bd`) key fallbacks in the snapshot
  upsert — the publisher never emits those keys.

### Tests
- `test_01_bd_to_utc` → `test_01_ws_dt_to_utc_aware` (publisher contract).
- New `test_02_ws_dt_to_utc_naive` (tolerance path).
- `test_03_trigger_to_utc` deleted (dead method).
- `test_31_update_message_targets_trigger_pin` rewritten as
  `test_31_update_message_ingests_full_snapshot` (matches publisher).
- New `test_25_pre_6am_only_creates_open_attendance` and
  `test_26_both_null_skipped` for the publisher's edge cases.
- New `test_34_snapshot_only_iterates_when_array` (non-list snapshot).

## [19.0.1.0.2] — 2026-06-24

### Added
- Initial module: production-ready attendance dashboard with enhanced views
- Enhanced list view: color-coded status, inline editing, avatar widget
- Enhanced kanban view: grouped by employee with IN/OUT + hours badge
- Enhanced search: Missing Check-Out filter, By Department grouping
- Clean professional form layout
- OWL attendance dashboard component (`attendance_dashboard.js`)
- Responsive CSS grid dashboard template (`attendance_dashboard.xml`)
- SCSS styles for dashboard, list, kanban, and form views
- Security: `ir.model.access.csv`

### Dependencies
- Extends `hr_attendance` (Odoo Community Edition)
